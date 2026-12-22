# Constraints in CP2K optimizations: which run type applies which constraint?

`MOTION/CONSTRAINT` has six kinds of constraints. This folder tests with small classical water, ammonia and TIP4P water dimers which run type keeps which of them.

**Result.** GEO_OPT, CELL_OPT and BAND apply none of HBONDS, G3X3, G4X6, COLLECTIVE and VIRTUAL_SITE. With the current CP2K master 0 of 65 such runs keep the constraint: 37 run to the end without any message about it, 20 stop with an error that does not name the constraint, and 8 (all VIRTUAL_SITE) stop with and without the constraint. With the pull request 65 of 65 stop at the start with a message that names the constraint sections. All other runs (molecular dynamics, path integrals, Monte Carlo and vibrational analysis with all constraints, optimizations with FIXED_ATOMS or RESTRAINT) give the same verdict and the same numbers with both versions.

With HBONDS, G3X3 and G4X6 the molecules fall apart: CP2K removes the force-field bonds and angles that the constraint replaces, but the optimizer does not apply the constraint.

## Test set

19 run types x 10 inputs (Monte Carlo: water only), 186 runs:

- MD_NVE, MD_NVT, MD_LANGEVIN, PINT (path integrals), GEO_OPT with BFGS, LBFGS, CG, FIRE, FIRE2 and the dimer method, CELL_OPT with BFGS, LBFGS, CG and FIRE, BAND with DIIS, MD and FIRE, MC, VIBRATIONAL_ANALYSIS.
- Water dimer: no constraint, COLLECTIVE (O-O distance 3.300 Å), HBONDS, G3X3, FIXED_ATOMS, COLLECTIVE with RESTRAINT. Ammonia dimer: no constraint, G4X6. TIP4P water dimer: no constraint, VIRTUAL_SITE together with G3X3.

The set is every combination of these run types and constraints; none was removed. Every constraint is set to its value in the start geometry, and this value is not the minimum of the force field, so a run that ignores the constraint leaves it. 30 steps each.

Trial runs before the final set showed errors in the inputs, which were corrected and all affected runs repeated: the constraints now act on whole molecules (`MOLECULE 1`), Monte Carlo has its cutoffs below half the cell and a restart file name, TIP4P water reads its bonds from a PSF file, and the fixed coordinates are equal in both end points of the band.

## Verdicts in `table_all_cases.md`

- **applied**: the largest deviation from the set value is below 1e-4 Å (restraint: below 0.01 Å; it is a spring). Fixed atoms in a cell optimization are compared in fractional coordinates.
- **ignored**: the set value is not kept.
- **partly**: only for the restraint: above 0.01 Å, but less than a tenth of the deviation without it (BAND with OPT_TYPE MD, 0.014 Å against 0.271 Å).
- **stops**: the message is quoted in the table.

## Extra checks (not counted in the 65)

`extra_checks/` holds two more inputs with their outputs; both run to the end with the current CP2K master and stop with the message with the pull request:

- `band_collective_variables`: the regtest `NEB/regtest-4/2gly_IT-NEB-CV.inp` without its `RESTRAINT` subsection (run it in the folder `tests/NEB/regtest-4` of CP2K, it reads files from there).
- `global_optimization`: a regtest of `SWARM/regtest-glbopt-1` with a `COLLECTIVE` constraint, two MPI ranks.

## Other findings, not changed by the pull request

- FIXED_ATOMS is not kept by BAND with OPT_TYPE MD, by path integrals and by Monte Carlo.
- Monte Carlo ignores COLLECTIVE, and with G3X3 it ends with a segmentation fault. HBONDS is kept in this Monte Carlo run.
- TIP4P water without VIRTUAL_SITE stops in most runs: nothing holds the massless charge.

## How to repeat

```
python3 make_inputs.py
./run_all.sh <cp2k.psmp> <CP2K data directory> current_CP2K_master 4
./run_all.sh <cp2k.psmp of the pull request> <CP2K data directory> this_pull_request 4
python3 make_table.py results_current_CP2K_master results_this_pull_request
```

`list_regtests.py <CP2K tree> GEO_OPT CELL_OPT BAND MC VIBRATIONAL_ANALYSIS` lists the regtests that combine such a run type with one of these constraints without RESTRAINT: there are none.

Versions: CP2K commit f6f46be501 (22 December 2026) without and with the pull request, GNU compilers 14.3, one MPI rank. The account name and the scratch path of the cluster are replaced by `user` and `/scratch/...` in all files (`neutral_paths.py`).
