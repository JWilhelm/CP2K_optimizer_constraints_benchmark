#!/usr/bin/env python3
"""Write one folder per run (run type x constraint kind) with a CP2K input: runs/<run type>/<constraint>/run.inp

Three small systems, all with a classical force field (FIST), complete in the input:
  water   two flexible water molecules; all O-H distances start at 1.000 A (force field: 0.9572 A), O...O at 3.300 A
  ammonia two flexible NH3 molecules; all N-H distances start at 1.070 A (force field: 1.040 A)
  tip4p   two four-site water molecules with a massless site M (virtual site), O-H 1.0003 A
Every constraint is set to the value of the start geometry, so an applied constraint keeps that value to the end.
The two fixed coordinates (atom 1: x, y, z; atom 5: x) are the same in both end points of the band.
Monte Carlo needs all cutoffs below half the cell, hence the larger Ewald ALPHA there.
MOLECULE 1 means all molecules of the first kind: HBONDS, G3X3, G4X6 and VIRTUAL_SITE act on both molecules.
"""
import math
import pathlib

# ---------------------------------------------------------------- geometry (Angstrom)
OO, OH, HOH = 3.30, 1.00, math.radians(104.52)
NH, HNH = 1.07, math.radians(108.0)
CELL = "12.0 9.0 9.0"
OH4, HOH4, M_WEIGHT = 1.00033, math.radians(109.47), 0.128012065


def add(*vectors):
    return tuple(sum(c) for c in zip(*vectors))


def scale(factor, vector):
    return tuple(factor*c for c in vector)


def rotate_x(vector, degrees):
    c, s = math.cos(math.radians(degrees)), math.sin(math.radians(degrees))
    x, y, z = vector
    return (x, c*y - s*z, s*y + c*z)


def donor_water(origin, oh, angle):
    """O, H, H with the first O-H bond along x, pointing to the second molecule"""
    return [origin, add(origin, (oh, 0.0, 0.0)), add(origin, (oh*math.cos(angle), oh*math.sin(angle), 0.0))]


def acceptor_water(origin, oh, angle, degrees):
    """O, H, H with both H atoms pointing away from the first molecule; molecular plane turned by <degrees> about x"""
    h1 = (oh*math.cos(angle/2), oh*math.sin(angle/2), 0.0)
    h2 = (oh*math.cos(angle/2), -oh*math.sin(angle/2), 0.0)
    return [origin, add(origin, rotate_x(h1, degrees)), add(origin, rotate_x(h2, degrees))]


def with_m_site(molecule):
    o, h1, h2 = molecule
    minus_o = scale(-1.0, o)
    return molecule + [add(o, scale(M_WEIGHT, add(h1, minus_o)), scale(M_WEIGHT, add(h2, minus_o)))]


def ammonia(origin, nh, degrees):
    sin_tilt = 2.0*math.sin(HNH/2)/math.sqrt(3.0)
    cos_tilt = math.sqrt(1.0 - sin_tilt**2)
    atoms = [origin]
    for k in range(3):
        phi = 2.0*math.pi*k/3.0
        atoms.append(add(origin, rotate_x((nh*cos_tilt, nh*sin_tilt*math.cos(phi), nh*sin_tilt*math.sin(phi)), degrees)))
    return atoms


O1, O2 = (4.0, 4.5, 4.5), (4.0 + OO, 4.5, 4.5)
GEOMETRY = {  # start geometry and second end point of the band (second molecule turned by 60 degrees)
    "water": [donor_water(O1, OH, HOH) + acceptor_water(O2, OH, HOH, turn) for turn in (90.0, 30.0)],
    "ammonia": [ammonia(O1, NH, 0.0) + ammonia(O2, NH, turn) for turn in (20.0, 60.0)],
    "tip4p": [with_m_site(donor_water(O1, OH4, HOH4)) + with_m_site(acceptor_water(O2, OH4, HOH4, turn)) for turn in (90.0, 30.0)],
}
NAMES = {"water": "O H H O H H".split(), "ammonia": "N H H H N H H H".split(), "tip4p": "OW HW HW MW OW HW HW MW".split()}
HH, HH4, HHN = 2*OH*math.sin(HOH/2), 2*OH4*math.sin(HOH4/2), 2*NH*math.sin(HNH/2)

# ---------------------------------------------------------------- constraints
COLLECTIVE = f"""    &COLLECTIVE
      COLVAR 1
      INTERMOLECULAR
      TARGET [angstrom] {OO:.6f}
{{restraint}}    &END COLLECTIVE
"""
CONSTRAINTS = {
    "water": {
        "none": "",
        "COLLECTIVE": COLLECTIVE.format(restraint=""),
        "HBONDS": f"    &HBONDS\n      ATOM_TYPE O\n      TARGETS [angstrom] {OH:.6f}\n    &END HBONDS\n",
        "G3X3": "    &G3X3\n      ATOMS 1 2 3\n      DISTANCES [angstrom] "
                f"{OH:.6f} {OH:.6f} {HH:.6f}\n      MOLECULE 1\n    &END G3X3\n",
        "FIXED_ATOMS": "    &FIXED_ATOMS\n      COMPONENTS_TO_FIX XYZ\n      LIST 1\n    &END FIXED_ATOMS\n"
                       "    &FIXED_ATOMS\n      COMPONENTS_TO_FIX X\n      LIST 5\n    &END FIXED_ATOMS\n",
        "COLLECTIVE_with_RESTRAINT": COLLECTIVE.format(restraint="      &RESTRAINT\n        K 5.0\n      &END RESTRAINT\n"),
    },
    "ammonia": {
        "none": "",
        "G4X6": "    &G4X6\n      ATOMS 1 2 3 4\n      DISTANCES [angstrom] "
                f"{NH:.6f} {NH:.6f} {NH:.6f} {HHN:.6f} {HHN:.6f} {HHN:.6f}\n      MOLECULE 1\n    &END G4X6\n",
    },
    "tip4p": {
        "none": "",
        "VIRTUAL_SITE": f"    &G3X3\n      ATOMS 1 2 3\n      DISTANCES [angstrom] {OH4:.6f} {OH4:.6f} {HH4:.6f}\n"
                        "      MOLECULE 1\n    &END G3X3\n    &VIRTUAL_SITE\n      ATOMS 4 2 1 3\n"
                        f"      PARAMETERS {M_WEIGHT} {M_WEIGHT}\n      MOLECULE 1\n    &END VIRTUAL_SITE\n",
    },
}

# ---------------------------------------------------------------- run types
STEPS = 30


def md(ensemble, extra=""):
    return ("MD", f"  &MD\n    ENSEMBLE {ensemble}\n    STEPS {STEPS}\n    TIMESTEP 0.5\n    TEMPERATURE 300\n{extra}  &END MD\n")


def optimiser(section, name, extra=""):
    return (section, f"  &{section}\n    OPTIMIZER {name}\n    MAX_ITER {STEPS}\n{extra}  &END {section}\n")


def band(name, optimiser_section):
    return ("BAND", "  &BAND\n    BAND_TYPE IT-NEB\n    NUMBER_OF_REPLICA 5\n    NPROC_REP 1\n    ALIGN_FRAMES F\n    ROTATE_FRAMES F\n"
            f"    K_SPRING 0.05\n    &OPTIMIZE_BAND\n      OPT_TYPE {name}\n      OPTIMIZE_END_POINTS F\n{optimiser_section}"
            "    &END OPTIMIZE_BAND\n{replicas}  &END BAND\n")


CG_LINE_SEARCH = "{i}&CG\n{i}  &LINE_SEARCH\n{i}    TYPE 2PNT\n{i}  &END LINE_SEARCH\n{i}&END CG\n"
DIMER = ("    TYPE TRANSITION_STATE\n" + CG_LINE_SEARCH.format(i="    ") +
         "    &TRANSITION_STATE\n      METHOD DIMER\n      &DIMER\n        DR 0.001\n        ANGLE_TOLERANCE [deg] 1.0\n"
         "        INTERPOLATE_GRADIENT\n        &ROT_OPT\n          OPTIMIZER CG\n          MAX_ITER 20\n" +
         CG_LINE_SEARCH.format(i="          ") + "        &END ROT_OPT\n      &END DIMER\n    &END TRANSITION_STATE\n")
CELL_PRESSURE = "    EXTERNAL_PRESSURE [bar] 1.0\n"
MC = ("MC", f"""  &MC
    ENSEMBLE TRADITIONAL
    ETA 0.0
    IPRINT 1
    LBIAS no
    LSTOP no
    NMOVES 1
    NSTEP {STEPS}
    PRESSURE 1.0
    RESTART no
    RESTART_FILE_NAME mc_restart
    TEMPERATURE 300.0
    VIRIAL_TEMPS 300.0
    &AVBMC
      AVBMC_ATOM 1
      AVBMC_RMAX 5.0
      AVBMC_RMIN 1.0
      PBIAS 0.5
    &END AVBMC
    &MAX_DISPLACEMENTS
      &BOX_DISPLACEMENTS
        RMVOLUME 500.0
      &END BOX_DISPLACEMENTS
      &MOL_DISPLACEMENTS
        RMANGLE 5.0
        RMBOND 0.05
        RMDIHEDRAL 3.0
        RMROT 20.0
        RMTRANS 0.3
      &END MOL_DISPLACEMENTS
    &END MAX_DISPLACEMENTS
    &MOVE_PROBABILITIES
      PMAVBMC 0.0
      PMHMC 0.0
      PMSWAP 0.0
      PMTRAION 0.5
      PMTRANS 1.0
      PMVOLUME 0.0
      &BOX_PROBABILITIES
        PMHMC_BOX 1.0
        PMVOL_BOX 1.0
      &END BOX_PROBABILITIES
      &MOL_PROBABILITIES
        PMAVBMC_MOL 1.0
        PMROT_MOL 1.0
        PMSWAP_MOL 1.0
        PMTRAION_MOL 1.0
        PMTRANS_MOL 1.0
      &END MOL_PROBABILITIES
    &END MOVE_PROBABILITIES
    &MOVE_UPDATES
      IUPTRANS 100
      IUPVOLUME 100
    &END MOVE_UPDATES
  &END MC
""")
RUNS = {
    "MD_NVE": md("NVE"),
    "MD_NVT": md("NVT", "    &THERMOSTAT\n      TYPE CSVR\n      &CSVR\n        TIMECON 100\n      &END CSVR\n    &END THERMOSTAT\n"),
    "MD_LANGEVIN": md("LANGEVIN", "    &LANGEVIN\n      GAMMA 0.004\n    &END LANGEVIN\n"),
    "PINT": ("PINT", f"  &PINT\n    P 4\n    PROC_PER_REPLICA 1\n    NUM_STEPS {STEPS}\n    DT 0.5\n    TEMP 300\n    NRESPA 1\n"
                     "    HARM_INT EXACT\n    TRANSFORMATION NORMAL\n  &END PINT\n"),
    **{f"GEO_OPT_{name}": optimiser("GEO_OPT", name) for name in ("BFGS", "LBFGS", "CG", "FIRE", "FIRE2")},
    "GEO_OPT_DIMER": optimiser("GEO_OPT", "CG", DIMER),
    **{f"CELL_OPT_{name}": optimiser("CELL_OPT", name, CELL_PRESSURE) for name in ("BFGS", "LBFGS", "CG", "FIRE")},
    "BAND_DIIS": band("DIIS", f"      &DIIS\n        MAX_STEPS {STEPS}\n      &END DIIS\n"),
    "BAND_MD": band("MD", f"      &MD\n        MAX_STEPS {STEPS}\n        TIMESTEP 0.5\n        TEMPERATURE 300\n      &END MD\n"),
    "BAND_FIRE": band("FIRE", f"      &FIRE\n        MAX_STEPS {STEPS}\n      &END FIRE\n"),
    "MC": MC,
    "VIBRATIONAL_ANALYSIS": ("VIBRATIONAL_ANALYSIS", "  &PRINT\n  &END PRINT\n"),
}

# ---------------------------------------------------------------- force fields


def bond(a, b, k, r0):
    return f"      &BOND\n        ATOMS {a} {b}\n        K [kcalmol*angstrom^-2] {k}\n        R0 [angstrom] {r0}\n      &END BOND\n"


def bend(a, b, c, k, theta0):
    return f"      &BEND\n        ATOMS {a} {b} {c}\n        K [kcalmol*rad^-2] {k}\n        THETA0 [deg] {theta0}\n      &END BEND\n"


def charge(a, q):
    return f"      &CHARGE\n        ATOM {a}\n        CHARGE {q}\n      &END CHARGE\n"


def lennard_jones(a, b, epsilon, sigma):
    return (f"        &LENNARD-JONES\n          ATOMS {a} {b}\n          EPSILON [kcalmol] {epsilon}\n"
            f"          SIGMA [angstrom] {sigma}\n          RCUT 4.4\n        &END LENNARD-JONES\n")


def nonbonded(*pairs):
    return "      &NONBONDED\n" + "".join(lennard_jones(*p) for p in pairs) + "      &END NONBONDED\n"


FORCEFIELD = {
    "water": bend("H", "O", "H", 55.0, 104.52) + bond("O", "H", 450.0, 0.9572) + charge("O", -0.8476) + charge("H", 0.4238) +
    nonbonded(("O", "O", 0.1521, 3.1506), ("O", "H", 0.0836, 1.7753), ("H", "H", 0.046, 0.4)),
    "ammonia": bend("H", "N", "H", 39.0, 106.5) + bond("N", "H", 403.0, 1.04) + charge("N", -1.14) + charge("H", 0.38) +
    nonbonded(("N", "N", 0.2, 3.2963), ("N", "H", 0.0959, 1.8482), ("H", "H", 0.046, 0.4)),
    "tip4p": "".join(bend(a, b, c, 0.0, 109.5) for a, b, c in
                     (("HW", "OW", "HW"), ("HW", "OW", "MW"), ("MW", "HW", "OW"), ("MW", "HW", "HW"), ("OW", "HW", "HW"),
                      ("OW", "MW", "HW"), ("HW", "MW", "HW"))) +
    bond("OW", "HW", 600.0, 0.9572) + bond("OW", "MW", 0.0, 0.15) + bond("HW", "MW", 0.0, 0.15) +
    charge("OW", 0.0) + charge("HW", 0.52) + charge("MW", -1.04) +
    nonbonded(("OW", "OW", 0.1521, 3.1506), ("OW", "HW", 0.0, 1.0), ("OW", "MW", 0.0, 1.0), ("HW", "HW", 0.0, 1.0),
              ("HW", "MW", 0.0, 1.0), ("MW", "MW", 0.0, 1.0)),
}
KINDS = {"water": "", "ammonia": "",
         "tip4p": "    &KIND OW\n      ELEMENT O\n    &END KIND\n    &KIND HW\n      ELEMENT H\n    &END KIND\n"
                  "    &KIND MW\n      ELEMENT H\n      MASS 0.0\n    &END KIND\n"}
WATER_PSF = """ PSF

   1 !NTITLE
     Topology file for water

     3   !NATOM
       1 WAT     1 WAT  O    O          0.000000     15.999400       0
       2 WAT     1 WAT  H    H          0.000000      1.008000       0
       3 WAT     1 WAT  H    H          0.000000      1.008000       0

     2   !NBOND
       1       2       1       3     

     1   !NTHETA
       2       1       3 

     0   !NPHI

     0   !NIMPHI

     0   !NDON

     0   !NACC

     0   !NNB
"""


TIP4P_PSF = """PSF EXT

         1 !NTITLE
   two TIP4P water molecules

         8 !NATOM
         1 MOL1     1        TIP      OW      OW      0.000000        15.999           0
         2 MOL1     1        TIP      HW      HW      0.520000         1.008           0
         3 MOL1     1        TIP      HW      HW      0.520000         1.008           0
         4 MOL1     1        TIP      MW      MW     -1.040000         0.000           0
         5 MOL1     2        TIP      OW      OW      0.000000        15.999           0
         6 MOL1     2        TIP      HW      HW      0.520000         1.008           0
         7 MOL1     2        TIP      HW      HW      0.520000         1.008           0
         8 MOL1     2        TIP      MW      MW     -1.040000         0.000           0

        10 !NBOND
         1         2         1         3         5         6         5         7
         4         2         4         3         8         6         8         7
         4         1         8         5

         2 !NTHETA
         2         1         3         6         5         7

         0 !NPHI

         0 !NIMPHI

         0 !NDON

         0 !NACC

         0 !NNB
"""


def coordinates(system, image, indent, with_names=True):
    return "".join(indent + (f"{name:3s}" if with_names else "") + "".join(f"{c:16.10f}" for c in atom) + "\n"
                   for name, atom in zip(NAMES[system], GEOMETRY[system][image]))


def topology(system, run):
    if run == "MC":
        return ("    &TOPOLOGY\n      CONNECTIVITY MOL_SET\n      &MOL_SET\n        &MOLECULE\n          CONN_FILE_NAME water.psf\n"
                "          NMOL 2\n        &END MOLECULE\n      &END MOL_SET\n    &END TOPOLOGY\n")
    if system == "tip4p":
        return "    &TOPOLOGY\n      CONN_FILE_FORMAT PSF\n      CONN_FILE_NAME tip4p.psf\n    &END TOPOLOGY\n"
    return ("    &TOPOLOGY\n      CONNECTIVITY GENERATE\n      &GENERATE\n        BONDLENGTH_MAX 1.5\n        CREATE_MOLECULES\n" +
            "      &END GENERATE\n    &END TOPOLOGY\n")


def write_input(folder, run, system, constraint):
    run_type, motion = RUNS[run]
    replicas = "".join(f"    &REPLICA\n      &COORD\n{coordinates(system, image, '        ', with_names=False)}      &END COORD\n    &END REPLICA\n"
                       for image in (0, 1))
    motion = motion.replace("{replicas}", replicas)
    section = CONSTRAINTS[system][constraint]
    if section:
        section = f"  &CONSTRAINT\n{section}  &END CONSTRAINT\n"
    vibrations = "&VIBRATIONAL_ANALYSIS\n  DX 0.001\n  INTENSITIES F\n&END VIBRATIONAL_ANALYSIS\n\n" if run == "VIBRATIONAL_ANALYSIS" else ""
    colvar = "    &COLVAR\n      &DISTANCE\n        ATOMS 1 4\n      &END DISTANCE\n    &END COLVAR\n" if system == "water" else ""
    text = f"""&GLOBAL
  PROJECT run
  RUN_TYPE {run_type}
  PRINT_LEVEL MEDIUM
&END GLOBAL

{vibrations}&MOTION
{section}{motion}&END MOTION

&FORCE_EVAL
  METHOD FIST
  STRESS_TENSOR ANALYTICAL
  &MM
    &FORCEFIELD
{FORCEFIELD[system]}    &END FORCEFIELD
    &POISSON
      &EWALD
        ALPHA {0.80 if run == "MC" else 0.44}
        EWALD_TYPE EWALD
        GMAX 25
      &END EWALD
    &END POISSON
  &END MM
  &SUBSYS
    &CELL
      ABC {CELL}
    &END CELL
{colvar}    &COORD
{coordinates(system, 0, "      ")}    &END COORD
{KINDS[system]}{topology(system, run)}  &END SUBSYS
&END FORCE_EVAL
"""
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "run.inp").write_text(text)
    if run == "MC":
        (folder / "water.psf").write_text(WATER_PSF)
    if system == "tip4p":
        (folder / "tip4p.psf").write_text(TIP4P_PSF)


if __name__ == "__main__":
    root = pathlib.Path(__file__).resolve().parent / "runs"
    count = 0
    for run in RUNS:
        for system, kinds in CONSTRAINTS.items():
            if run == "MC" and system != "water":
                continue  # Monte Carlo needs a connectivity file per molecule: water only
            for constraint in kinds:
                write_input(root / run / f"{system}_{constraint}", run, system, constraint)
                count += 1
    print(count, "inputs written")
