#!/usr/bin/env python3
"""Compare the constrained quantity at the end of every run with the value set in the input and with the same run without
the constraint. Usage: make_table.py <results folder> ...   -> table_all_cases.md

applied   largest deviation from the set value below TOLERANCE (restraint: below RESTRAINT_TOLERANCE)
ignored   the set value is not kept
partly    restraint only: above RESTRAINT_TOLERANCE, but less than a tenth of the deviation without the restraint
stops     CP2K stopped; the message is quoted
In a cell optimisation CP2K keeps fixed atoms at their fractional coordinates; these are compared.
The column "identical" says whether every final coordinate equals that of the run without the constraint. HBONDS, G3X3
and G4X6 inside a molecule differ: CP2K removes the force-field bonds and angles that a constraint replaces.
"""
import math
import pathlib
import re
import sys

import make_inputs as mi

TOLERANCE = 1.0e-4            # Angstrom; SHAKE_TOLERANCE is 1e-6 in internal units
RESTRAINT_TOLERANCE = 1.0e-2  # Angstrom; a restraint is a spring, the value is only close to the one set
SAME = 1.0e-9                 # Angstrom, digits printed in the trajectory: 1e-10


def last_frame(path):
    lines = path.read_text().splitlines()
    natom = int(lines[0])
    frame = lines[len(lines) - len(lines) % (natom + 2) - natom:][:natom]
    return [[float(x) for x in line.split()[1:4]] for line in frame]


def final_coordinates(folder, run):
    """list of geometries: one, or the three moving images of the band"""
    if run.startswith("BAND"):
        files = [folder / f"run-pos-Replica_nr_{k}-1.xyz" for k in (2, 3, 4)]
    elif run == "PINT":
        files = [folder / "run-centroid-pos-1.xyz"]
    elif run == "MC":
        files = [folder / "mc_coordinates"]
    else:
        files = [folder / "run-pos-1.xyz"]
    return [last_frame(f) for f in files if f.is_file() and f.stat().st_size > 0]


def distance(r, i, j):
    return math.dist(r[i - 1], r[j - 1])


def to_start_cell(r, folder):
    """positions with the same fractional coordinates in the start cell; final cell from its lengths and angles (6 decimals)"""
    text = (folder / "run.out").read_text()
    a, b, c = (float(re.findall(rf"CELL\| Vector {x} .*= +(\S+)", text)[-1]) for x in "abc")
    alpha, beta, gamma = (math.radians(float(re.findall(rf"CELL\| Angle .*{x}.*: +(\S+)", text)[-1])) for x in ("alpha", "beta", "gamma"))
    cx, cy = c*math.cos(beta), c*(math.cos(alpha) - math.cos(beta)*math.cos(gamma))/math.sin(gamma)
    cz = math.sqrt(c*c - cx*cx - cy*cy)
    start, result = [float(x) for x in mi.CELL.split()], []
    for x, y, z in r:
        s3 = z/cz
        s2 = (y - s3*cy)/(b*math.sin(gamma))
        s1 = (x - s2*b*math.cos(gamma) - s3*cx)/a
        result.append([s1*start[0], s2*start[1], s3*start[2]])
    return result


def deviations(constraint, r, start):
    """deviation of every constrained quantity from the set value and a name for the largest one"""
    if constraint in ("COLLECTIVE", "COLLECTIVE_with_RESTRAINT"):
        return {"O1-O4 distance": distance(r, 1, 4) - mi.OO}
    if constraint == "HBONDS":
        return {f"O{i}-H{j} distance": distance(r, i, j) - mi.OH for i, j in ((1, 2), (1, 3), (4, 5), (4, 6))}
    if constraint == "G3X3":
        return {f"{a}{o + i}-H{o + j} distance": distance(r, o + i, o + j) - d for o in (0, 3)
                for a, i, j, d in (("O", 1, 2, mi.OH), ("O", 1, 3, mi.OH), ("H", 2, 3, mi.HH))}
    if constraint == "G4X6":
        return {f"{'N' if i == 1 else 'H'}{n + i}-H{n + j} distance": distance(r, n + i, n + j) - (mi.NH if i == 1 else mi.HHN)
                for n in (0, 4) for i, j in ((1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4))}
    if constraint == "VIRTUAL_SITE":
        result = {}
        for o in (1, 5):
            ideal = [x + mi.M_WEIGHT*(h1 - x) + mi.M_WEIGHT*(h2 - x) for x, h1, h2 in zip(r[o - 1], r[o], r[o + 1])]
            result[f"position of site M{o + 3}"] = math.dist(r[o + 2], ideal)
            result[f"O{o}-H{o + 1} distance"] = distance(r, o, o + 1) - mi.OH4
        return result
    if constraint == "FIXED_ATOMS":
        return {"position of O1": math.dist(r[0], start[0]), "x of H5": r[4][0] - start[4][0]}
    raise ValueError(constraint)


def stop_message(folder):
    """text of the first box with [ABORT] in the outputs, without the drawing at its left side"""
    for path in sorted(folder.glob("run*.out"), reverse=True):
        lines = path.read_text(errors="replace").splitlines()
        for i, line in enumerate(lines):
            if "[ABORT]" in line:
                first = max(k for k in range(i) if lines[k].startswith(" ****")) + 1
                last = min(k for k in range(i, len(lines)) if lines[k].startswith(" ****"))
                words = " ".join(x[12:].rstrip("* ").strip() for x in lines[first:last])
                return " ".join(words.split())
    return "no message, exit code " + (folder / "exit_code").read_text().strip()


def frequencies(folder):
    text = (folder / "run.out").read_text()
    return [float(x) for line in re.findall(r"VIB\|Frequency.*", text) for x in line.split()[2:]]


def evaluate(results, run, system, constraint):
    folder, reference = results / run / f"{system}_{constraint}", results / run / f"{system}_none"
    if (folder / "exit_code").read_text().strip() != "0":
        message = stop_message(folder)
        if "does not apply these MOTION/CONSTRAINT sections" in message:
            return dict(verdict="stops with the new message", message=message)
        also = (reference / "exit_code").read_text().strip() != "0"
        return dict(verdict="stops, also without the constraint" if also else "stops, other message", message=message)
    if run == "VIBRATIONAL_ANALYSIS":
        a, b = frequencies(folder), frequencies(reference)
        same = len(a) == len(b) > 0 and max(abs(x - y) for x, y in zip(a, b)) < 1e-6
        return dict(verdict=f"{len(a)} modes ({len(b)} without)" + (", same" if same else ", differ"), quantity="frequencies", identical=same)
    geometries = final_coordinates(folder, run)
    if not geometries:
        return dict(verdict="no trajectory")
    if run.startswith("CELL_OPT") and constraint == "FIXED_ATOMS":  # atoms are fixed relative to the cell
        geometries = [to_start_cell(r, folder) for r in geometries]
    starts = [mi.GEOMETRY[system][0]]*len(geometries)
    if run.startswith("BAND"):  # start images: linear interpolation between the two end points
        starts = [[[x + (y - x)*k/4 for x, y in zip(a, b)] for a, b in zip(*mi.GEOMETRY[system])] for k in (1, 2, 3)]
    worst = max(((abs(v), k, v) for r, s in zip(geometries, starts) for k, v in deviations(constraint, r, s).items()))
    others = final_coordinates(reference, run)
    same = len(others) == len(geometries) and all(math.dist(a, b) < SAME for r, s in zip(geometries, others) for a, b in zip(r, s))
    control = max(abs(v) for r, s in zip(others, starts) for v in deviations(constraint, r, s).values()) if others else None
    restraint = constraint.endswith("RESTRAINT")
    verdict = "applied" if worst[0] < (RESTRAINT_TOLERANCE if restraint else TOLERANCE) else "ignored"
    if restraint and verdict == "ignored" and worst[0] < 0.1*control:
        verdict = "partly"
    return dict(verdict=verdict, quantity=worst[1], deviation=worst[2], control=control, identical=same)


def main():
    folders = [pathlib.Path(p) for p in sys.argv[1:]]
    kinds = [k for v in mi.CONSTRAINTS.values() for k in v if k != "none"]
    number = lambda x: "" if x is None else f"{x:.6f}"
    matrix, details = [], []
    for f in folders:
        name = f.name.replace("results_", "").replace("_", " ")
        matrix += [f"## {name}", "", "| run type | " + " | ".join(kinds) + " |", "|" + "---|"*(len(kinds) + 1)]
        details += [f"## All numbers, {name}", "", "| run type | constraint | verdict | quantity or message | deviation from the set value [Å] | "
                    "largest deviation without the constraint [Å] | final coordinates identical to the run without it |", "|" + "---|"*7]
        for run in mi.RUNS:
            row = []
            for system, constraints in mi.CONSTRAINTS.items():
                for constraint in constraints:
                    if constraint == "none":
                        continue
                    if not (f / run / f"{system}_{constraint}").is_dir():
                        row.append("-")
                        continue
                    r = evaluate(f, run, system, constraint)
                    row.append(r["verdict"])
                    details.append("| " + " | ".join([run, constraint, r["verdict"], r.get("quantity") or r.get("message", ""),
                                   number(r.get("deviation")), number(r.get("control")),
                                   {None: "", True: "yes", False: "no"}[r.get("identical")]]) + " |")
            matrix.append(f"| {run} | " + " | ".join(row) + " |")
        matrix.append("")
        details.append("")
    pathlib.Path("table_all_cases.md").write_text("\n".join(["# Table of all test cases", ""] + matrix + details))


main()
