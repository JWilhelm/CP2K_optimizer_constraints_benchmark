# Table of all test cases

## current CP2K master

| run type | COLLECTIVE | HBONDS | G3X3 | FIXED_ATOMS | COLLECTIVE_with_RESTRAINT | G4X6 | VIRTUAL_SITE |
|---|---|---|---|---|---|---|---|
| MD_NVE | applied | applied | applied | applied | applied | applied | applied |
| MD_NVT | applied | applied | applied | applied | applied | applied | applied |
| MD_LANGEVIN | applied | applied | applied | applied | applied | applied | applied |
| PINT | applied | applied | applied | ignored | applied | applied | stops, also without the constraint |
| GEO_OPT_BFGS | ignored | ignored | ignored | applied | applied | ignored | stops, also without the constraint |
| GEO_OPT_LBFGS | ignored | stops, other message | stops, other message | applied | applied | stops, other message | stops, also without the constraint |
| GEO_OPT_CG | ignored | stops, other message | stops, other message | applied | applied | stops, other message | stops, also without the constraint |
| GEO_OPT_FIRE | ignored | ignored | ignored | applied | applied | ignored | stops, other message |
| GEO_OPT_FIRE2 | ignored | ignored | ignored | applied | applied | ignored | ignored |
| GEO_OPT_DIMER | ignored | ignored | ignored | applied | applied | ignored | ignored |
| CELL_OPT_BFGS | ignored | ignored | ignored | applied | applied | ignored | stops, also without the constraint |
| CELL_OPT_LBFGS | ignored | stops, other message | stops, other message | applied | applied | stops, other message | stops, also without the constraint |
| CELL_OPT_CG | ignored | stops, other message | stops, other message | applied | applied | stops, other message | stops, also without the constraint |
| CELL_OPT_FIRE | ignored | ignored | ignored | applied | applied | ignored | stops, other message |
| BAND_DIIS | ignored | stops, other message | stops, other message | applied | applied | stops, other message | stops, also without the constraint |
| BAND_MD | ignored | stops, other message | ignored | ignored | partly | ignored | stops, also without the constraint |
| BAND_FIRE | ignored | stops, other message | ignored | applied | applied | ignored | stops, other message |
| MC | ignored | applied | stops, other message | ignored | applied | - | - |
| VIBRATIONAL_ANALYSIS | 12 modes (12 without), same | 12 modes (12 without), differ | 12 modes (12 without), differ | 12 modes (12 without), differ | 12 modes (12 without), differ | 18 modes (18 without), differ | stops, also without the constraint |

## this pull request

| run type | COLLECTIVE | HBONDS | G3X3 | FIXED_ATOMS | COLLECTIVE_with_RESTRAINT | G4X6 | VIRTUAL_SITE |
|---|---|---|---|---|---|---|---|
| MD_NVE | applied | applied | applied | applied | applied | applied | applied |
| MD_NVT | applied | applied | applied | applied | applied | applied | applied |
| MD_LANGEVIN | applied | applied | applied | applied | applied | applied | applied |
| PINT | applied | applied | applied | ignored | applied | applied | stops, also without the constraint |
| GEO_OPT_BFGS | stops with the new message | stops with the new message | stops with the new message | applied | applied | stops with the new message | stops with the new message |
| GEO_OPT_LBFGS | stops with the new message | stops with the new message | stops with the new message | applied | applied | stops with the new message | stops with the new message |
| GEO_OPT_CG | stops with the new message | stops with the new message | stops with the new message | applied | applied | stops with the new message | stops with the new message |
| GEO_OPT_FIRE | stops with the new message | stops with the new message | stops with the new message | applied | applied | stops with the new message | stops with the new message |
| GEO_OPT_FIRE2 | stops with the new message | stops with the new message | stops with the new message | applied | applied | stops with the new message | stops with the new message |
| GEO_OPT_DIMER | stops with the new message | stops with the new message | stops with the new message | applied | applied | stops with the new message | stops with the new message |
| CELL_OPT_BFGS | stops with the new message | stops with the new message | stops with the new message | applied | applied | stops with the new message | stops with the new message |
| CELL_OPT_LBFGS | stops with the new message | stops with the new message | stops with the new message | applied | applied | stops with the new message | stops with the new message |
| CELL_OPT_CG | stops with the new message | stops with the new message | stops with the new message | applied | applied | stops with the new message | stops with the new message |
| CELL_OPT_FIRE | stops with the new message | stops with the new message | stops with the new message | applied | applied | stops with the new message | stops with the new message |
| BAND_DIIS | stops with the new message | stops with the new message | stops with the new message | applied | applied | stops with the new message | stops with the new message |
| BAND_MD | stops with the new message | stops with the new message | stops with the new message | ignored | partly | stops with the new message | stops with the new message |
| BAND_FIRE | stops with the new message | stops with the new message | stops with the new message | applied | applied | stops with the new message | stops with the new message |
| MC | ignored | applied | stops, other message | ignored | applied | - | - |
| VIBRATIONAL_ANALYSIS | 12 modes (12 without), same | 12 modes (12 without), differ | 12 modes (12 without), differ | 12 modes (12 without), differ | 12 modes (12 without), differ | 18 modes (18 without), differ | stops, also without the constraint |

## All numbers, current CP2K master

| run type | constraint | verdict | quantity or message | deviation from the set value [Å] | largest deviation without the constraint [Å] | final coordinates identical to the run without it |
|---|---|---|---|---|---|---|
| MD_NVE | COLLECTIVE | applied | O1-O4 distance | -0.000000 | 0.067079 | no |
| MD_NVE | HBONDS | applied | O4-H5 distance | 0.000000 | 0.083847 | no |
| MD_NVE | G3X3 | applied | H2-H3 distance | 0.000000 | 0.156467 | no |
| MD_NVE | FIXED_ATOMS | applied | x of H5 | -0.000000 | 0.056226 | no |
| MD_NVE | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | -0.002981 | 0.067079 | no |
| MD_NVE | G4X6 | applied | H3-H4 distance | -0.000000 | 0.216518 | no |
| MD_NVE | VIRTUAL_SITE | applied | O5-H6 distance | 0.000000 | 0.000000 | no |
| MD_NVT | COLLECTIVE | applied | O1-O4 distance | -0.000000 | 0.073343 | no |
| MD_NVT | HBONDS | applied | O4-H5 distance | 0.000000 | 0.082996 | no |
| MD_NVT | G3X3 | applied | H2-H3 distance | 0.000000 | 0.156547 | no |
| MD_NVT | FIXED_ATOMS | applied | x of H5 | -0.000000 | 0.061263 | no |
| MD_NVT | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | -0.002908 | 0.073343 | no |
| MD_NVT | G4X6 | applied | H2-H3 distance | -0.000000 | 0.229325 | no |
| MD_NVT | VIRTUAL_SITE | applied | O1-H2 distance | -0.000000 | 0.000000 | no |
| MD_LANGEVIN | COLLECTIVE | applied | O1-O4 distance | 0.000000 | 0.082266 | no |
| MD_LANGEVIN | HBONDS | applied | O4-H5 distance | -0.000000 | 0.092529 | no |
| MD_LANGEVIN | G3X3 | applied | H5-H6 distance | 0.000000 | 0.163203 | no |
| MD_LANGEVIN | FIXED_ATOMS | applied | x of H5 | -0.000000 | 0.058029 | no |
| MD_LANGEVIN | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | -0.000763 | 0.082266 | no |
| MD_LANGEVIN | G4X6 | applied | H6-H8 distance | -0.000000 | 0.235586 | no |
| MD_LANGEVIN | VIRTUAL_SITE | applied | O1-H2 distance | -0.000000 | 0.000000 | no |
| PINT | COLLECTIVE | applied | O1-O4 distance | -0.000000 | 0.010520 | no |
| PINT | HBONDS | applied | O1-H2 distance | -0.000000 | 0.097900 | no |
| PINT | G3X3 | applied | H2-H3 distance | 0.000000 | 0.212013 | no |
| PINT | FIXED_ATOMS | ignored | x of H5 | -0.419903 | 0.205079 | no |
| PINT | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | -0.002611 | 0.010520 | no |
| PINT | G4X6 | applied | H6-H7 distance | -0.000000 | 0.217679 | no |
| PINT | VIRTUAL_SITE | stops, also without the constraint | Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:454 |  |  |  |
| GEO_OPT_BFGS | COLLECTIVE | ignored | O1-O4 distance | -0.549542 | 0.549542 | yes |
| GEO_OPT_BFGS | HBONDS | ignored | O1-H2 distance | 6.102990 | 0.044717 | no |
| GEO_OPT_BFGS | G3X3 | ignored | O4-H6 distance | 6.868153 | 0.076427 | no |
| GEO_OPT_BFGS | FIXED_ATOMS | applied | x of H5 | -0.000000 | 0.308018 | no |
| GEO_OPT_BFGS | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | -0.000197 | 0.549542 | no |
| GEO_OPT_BFGS | G4X6 | ignored | N1-H2 distance | 4.520312 | 0.099144 | no |
| GEO_OPT_BFGS | VIRTUAL_SITE | stops, also without the constraint | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| GEO_OPT_LBFGS | COLLECTIVE | ignored | O1-O4 distance | -0.551921 | 0.551921 | yes |
| GEO_OPT_LBFGS | HBONDS | stops, other message | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| GEO_OPT_LBFGS | G3X3 | stops, other message | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| GEO_OPT_LBFGS | FIXED_ATOMS | applied | x of H5 | -0.000000 | 0.311003 | no |
| GEO_OPT_LBFGS | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | -0.000198 | 0.551921 | no |
| GEO_OPT_LBFGS | G4X6 | stops, other message | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| GEO_OPT_LBFGS | VIRTUAL_SITE | stops, also without the constraint | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| GEO_OPT_CG | COLLECTIVE | ignored | O1-O4 distance | -0.545287 | 0.545287 | yes |
| GEO_OPT_CG | HBONDS | stops, other message | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| GEO_OPT_CG | G3X3 | stops, other message | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| GEO_OPT_CG | FIXED_ATOMS | applied | x of H5 | -0.000000 | 0.303925 | no |
| GEO_OPT_CG | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | -0.000172 | 0.545287 | no |
| GEO_OPT_CG | G4X6 | stops, other message | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| GEO_OPT_CG | VIRTUAL_SITE | stops, also without the constraint | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| GEO_OPT_FIRE | COLLECTIVE | ignored | O1-O4 distance | -0.015508 | 0.015508 | yes |
| GEO_OPT_FIRE | HBONDS | ignored | O1-H2 distance | 1.014769 | 0.043680 | no |
| GEO_OPT_FIRE | G3X3 | ignored | O1-H2 distance | 0.874251 | 0.078073 | no |
| GEO_OPT_FIRE | FIXED_ATOMS | applied | x of H5 | -0.000000 | 0.018742 | no |
| GEO_OPT_FIRE | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | 0.000169 | 0.015508 | no |
| GEO_OPT_FIRE | G4X6 | ignored | N1-H2 distance | 1.625522 | 0.103878 | no |
| GEO_OPT_FIRE | VIRTUAL_SITE | stops, other message | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| GEO_OPT_FIRE2 | COLLECTIVE | ignored | O1-O4 distance | -0.133472 | 0.133472 | yes |
| GEO_OPT_FIRE2 | HBONDS | ignored | O1-H2 distance | 0.813139 | 0.043475 | no |
| GEO_OPT_FIRE2 | G3X3 | ignored | O1-H2 distance | 0.770260 | 0.076085 | no |
| GEO_OPT_FIRE2 | FIXED_ATOMS | applied | x of H5 | -0.000000 | 0.081020 | no |
| GEO_OPT_FIRE2 | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | -0.000863 | 0.133472 | no |
| GEO_OPT_FIRE2 | G4X6 | ignored | N5-H8 distance | 0.690195 | 0.096903 | no |
| GEO_OPT_FIRE2 | VIRTUAL_SITE | ignored | O1-H2 distance | 1.305906 | 0.870827 | no |
| GEO_OPT_DIMER | COLLECTIVE | ignored | O1-O4 distance | 2.950963 | 2.950963 | yes |
| GEO_OPT_DIMER | HBONDS | ignored | O4-H6 distance | -0.264185 | 0.019317 | no |
| GEO_OPT_DIMER | G3X3 | ignored | O1-H2 distance | -0.521892 | 0.059728 | no |
| GEO_OPT_DIMER | FIXED_ATOMS | applied | x of H5 | -0.000000 | 2.060744 | no |
| GEO_OPT_DIMER | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | 0.000169 | 2.950963 | no |
| GEO_OPT_DIMER | G4X6 | ignored | N5-H8 distance | -0.126390 | 0.116055 | no |
| GEO_OPT_DIMER | VIRTUAL_SITE | ignored | position of site M8 | 1.173998 | 1.040198 | no |
| CELL_OPT_BFGS | COLLECTIVE | ignored | O1-O4 distance | -0.552585 | 0.552585 | yes |
| CELL_OPT_BFGS | HBONDS | ignored | O1-H2 distance | 2.705366 | 0.044703 | no |
| CELL_OPT_BFGS | G3X3 | ignored | O1-H2 distance | 5.960959 | 0.075622 | no |
| CELL_OPT_BFGS | FIXED_ATOMS | applied | position of O1 | 0.000000 | 0.424661 | no |
| CELL_OPT_BFGS | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | 0.004594 | 0.552585 | no |
| CELL_OPT_BFGS | G4X6 | ignored | N1-H2 distance | 6.922257 | 0.100342 | no |
| CELL_OPT_BFGS | VIRTUAL_SITE | stops, also without the constraint | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| CELL_OPT_LBFGS | COLLECTIVE | ignored | O1-O4 distance | -0.555700 | 0.555700 | yes |
| CELL_OPT_LBFGS | HBONDS | stops, other message | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| CELL_OPT_LBFGS | G3X3 | stops, other message | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| CELL_OPT_LBFGS | FIXED_ATOMS | applied | position of O1 | 0.000000 | 0.428754 | no |
| CELL_OPT_LBFGS | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | -0.001244 | 0.555700 | no |
| CELL_OPT_LBFGS | G4X6 | stops, other message | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| CELL_OPT_LBFGS | VIRTUAL_SITE | stops, also without the constraint | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| CELL_OPT_CG | COLLECTIVE | ignored | O1-O4 distance | -0.547025 | 0.547025 | yes |
| CELL_OPT_CG | HBONDS | stops, other message | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| CELL_OPT_CG | G3X3 | stops, other message | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| CELL_OPT_CG | FIXED_ATOMS | applied | x of H5 | -0.000000 | 0.416249 | no |
| CELL_OPT_CG | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | -0.000164 | 0.547025 | no |
| CELL_OPT_CG | G4X6 | stops, other message | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| CELL_OPT_CG | VIRTUAL_SITE | stops, also without the constraint | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| CELL_OPT_FIRE | COLLECTIVE | ignored | O1-O4 distance | -0.017649 | 0.017649 | yes |
| CELL_OPT_FIRE | HBONDS | ignored | O1-H2 distance | 1.012541 | 0.043698 | no |
| CELL_OPT_FIRE | G3X3 | ignored | O1-H2 distance | 0.874065 | 0.078038 | no |
| CELL_OPT_FIRE | FIXED_ATOMS | applied | position of O1 | 0.000000 | 0.019668 | no |
| CELL_OPT_FIRE | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | 0.000092 | 0.017649 | no |
| CELL_OPT_FIRE | G4X6 | ignored | N1-H2 distance | 1.642215 | 0.101937 | no |
| CELL_OPT_FIRE | VIRTUAL_SITE | stops, other message | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| BAND_DIIS | COLLECTIVE | ignored | O1-O4 distance | -0.131078 | 0.131078 | yes |
| BAND_DIIS | HBONDS | stops, other message | CPASSERT failed motion/neb_methods.F:187 |  |  |  |
| BAND_DIIS | G3X3 | stops, other message | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| BAND_DIIS | FIXED_ATOMS | applied | x of H5 | -0.000000 | 0.072293 | no |
| BAND_DIIS | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | -0.001151 | 0.131078 | no |
| BAND_DIIS | G4X6 | stops, other message | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| BAND_DIIS | VIRTUAL_SITE | stops, also without the constraint | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| BAND_MD | COLLECTIVE | ignored | O1-O4 distance | -0.270986 | 0.270986 | yes |
| BAND_MD | HBONDS | stops, other message | CPASSERT failed motion/neb_methods.F:187 |  |  |  |
| BAND_MD | G3X3 | ignored | O1-H2 distance | 0.962375 | 0.111562 | no |
| BAND_MD | FIXED_ATOMS | ignored | x of H5 | 0.273093 | 0.146238 | no |
| BAND_MD | COLLECTIVE_with_RESTRAINT | partly | O1-O4 distance | 0.014362 | 0.270986 | no |
| BAND_MD | G4X6 | ignored | N1-H3 distance | 0.500541 | 0.279991 | no |
| BAND_MD | VIRTUAL_SITE | stops, also without the constraint | Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:454 |  |  |  |
| BAND_FIRE | COLLECTIVE | ignored | O1-O4 distance | -0.022179 | 0.022179 | yes |
| BAND_FIRE | HBONDS | stops, other message | CPASSERT failed motion/neb_methods.F:187 |  |  |  |
| BAND_FIRE | G3X3 | ignored | O1-H2 distance | 0.876283 | 0.075454 | no |
| BAND_FIRE | FIXED_ATOMS | applied | x of H5 | -0.000000 | 0.021490 | no |
| BAND_FIRE | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | 0.000747 | 0.022179 | no |
| BAND_FIRE | G4X6 | ignored | N1-H2 distance | 1.624421 | 0.093216 | no |
| BAND_FIRE | VIRTUAL_SITE | stops, other message | Geometry check failed due to close atomic contacts fist_neighbor_lists.F:616 |  |  |  |
| MC | COLLECTIVE | ignored | O1-O4 distance | -0.398837 | 0.398837 | yes |
| MC | HBONDS | applied | O4-H6 distance | -0.000000 | 0.095245 | no |
| MC | G3X3 | stops, other message | no message, exit code 139 |  |  |  |
| MC | FIXED_ATOMS | ignored | x of H5 | -0.743348 | 0.743348 | yes |
| MC | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | 0.004364 | 0.398837 | no |
| VIBRATIONAL_ANALYSIS | COLLECTIVE | 12 modes (12 without), same | frequencies |  |  | yes |
| VIBRATIONAL_ANALYSIS | HBONDS | 12 modes (12 without), differ | frequencies |  |  | no |
| VIBRATIONAL_ANALYSIS | G3X3 | 12 modes (12 without), differ | frequencies |  |  | no |
| VIBRATIONAL_ANALYSIS | FIXED_ATOMS | 12 modes (12 without), differ | frequencies |  |  | no |
| VIBRATIONAL_ANALYSIS | COLLECTIVE_with_RESTRAINT | 12 modes (12 without), differ | frequencies |  |  | no |
| VIBRATIONAL_ANALYSIS | G4X6 | 18 modes (18 without), differ | frequencies |  |  | no |
| VIBRATIONAL_ANALYSIS | VIRTUAL_SITE | stops, also without the constraint | CPASSERT failed motion/vibrational_analysis.F:232 |  |  |  |

## All numbers, this pull request

| run type | constraint | verdict | quantity or message | deviation from the set value [Å] | largest deviation without the constraint [Å] | final coordinates identical to the run without it |
|---|---|---|---|---|---|---|
| MD_NVE | COLLECTIVE | applied | O1-O4 distance | -0.000000 | 0.067079 | no |
| MD_NVE | HBONDS | applied | O4-H5 distance | 0.000000 | 0.083847 | no |
| MD_NVE | G3X3 | applied | H2-H3 distance | 0.000000 | 0.156467 | no |
| MD_NVE | FIXED_ATOMS | applied | x of H5 | -0.000000 | 0.056226 | no |
| MD_NVE | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | -0.002981 | 0.067079 | no |
| MD_NVE | G4X6 | applied | H3-H4 distance | -0.000000 | 0.216518 | no |
| MD_NVE | VIRTUAL_SITE | applied | O5-H6 distance | 0.000000 | 0.000000 | no |
| MD_NVT | COLLECTIVE | applied | O1-O4 distance | -0.000000 | 0.073343 | no |
| MD_NVT | HBONDS | applied | O4-H5 distance | 0.000000 | 0.082996 | no |
| MD_NVT | G3X3 | applied | H2-H3 distance | 0.000000 | 0.156547 | no |
| MD_NVT | FIXED_ATOMS | applied | x of H5 | -0.000000 | 0.061263 | no |
| MD_NVT | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | -0.002908 | 0.073343 | no |
| MD_NVT | G4X6 | applied | H2-H3 distance | -0.000000 | 0.229325 | no |
| MD_NVT | VIRTUAL_SITE | applied | O1-H2 distance | -0.000000 | 0.000000 | no |
| MD_LANGEVIN | COLLECTIVE | applied | O1-O4 distance | 0.000000 | 0.082266 | no |
| MD_LANGEVIN | HBONDS | applied | O4-H5 distance | -0.000000 | 0.092529 | no |
| MD_LANGEVIN | G3X3 | applied | H5-H6 distance | 0.000000 | 0.163203 | no |
| MD_LANGEVIN | FIXED_ATOMS | applied | x of H5 | -0.000000 | 0.058029 | no |
| MD_LANGEVIN | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | -0.000763 | 0.082266 | no |
| MD_LANGEVIN | G4X6 | applied | H6-H8 distance | -0.000000 | 0.235586 | no |
| MD_LANGEVIN | VIRTUAL_SITE | applied | O1-H2 distance | -0.000000 | 0.000000 | no |
| PINT | COLLECTIVE | applied | O1-O4 distance | -0.000000 | 0.010520 | no |
| PINT | HBONDS | applied | O1-H2 distance | -0.000000 | 0.097900 | no |
| PINT | G3X3 | applied | H2-H3 distance | 0.000000 | 0.212013 | no |
| PINT | FIXED_ATOMS | ignored | x of H5 | -0.419903 | 0.205079 | no |
| PINT | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | -0.002611 | 0.010520 | no |
| PINT | G4X6 | applied | H6-H7 distance | -0.000000 | 0.217679 | no |
| PINT | VIRTUAL_SITE | stops, also without the constraint | Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:454 |  |  |  |
| GEO_OPT_BFGS | COLLECTIVE | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: COLLECTIVE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_BFGS | HBONDS | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: HBONDS. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_BFGS | G3X3 | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: G3X3. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_BFGS | FIXED_ATOMS | applied | x of H5 | -0.000000 | 0.308018 | no |
| GEO_OPT_BFGS | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | -0.000197 | 0.549542 | no |
| GEO_OPT_BFGS | G4X6 | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: G4X6. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_BFGS | VIRTUAL_SITE | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: G3X3 VIRTUAL_SITE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_LBFGS | COLLECTIVE | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: COLLECTIVE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_LBFGS | HBONDS | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: HBONDS. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_LBFGS | G3X3 | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: G3X3. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_LBFGS | FIXED_ATOMS | applied | x of H5 | -0.000000 | 0.311003 | no |
| GEO_OPT_LBFGS | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | -0.000198 | 0.551921 | no |
| GEO_OPT_LBFGS | G4X6 | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: G4X6. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_LBFGS | VIRTUAL_SITE | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: G3X3 VIRTUAL_SITE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_CG | COLLECTIVE | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: COLLECTIVE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_CG | HBONDS | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: HBONDS. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_CG | G3X3 | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: G3X3. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_CG | FIXED_ATOMS | applied | x of H5 | -0.000000 | 0.303925 | no |
| GEO_OPT_CG | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | -0.000172 | 0.545287 | no |
| GEO_OPT_CG | G4X6 | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: G4X6. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_CG | VIRTUAL_SITE | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: G3X3 VIRTUAL_SITE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_FIRE | COLLECTIVE | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: COLLECTIVE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_FIRE | HBONDS | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: HBONDS. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_FIRE | G3X3 | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: G3X3. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_FIRE | FIXED_ATOMS | applied | x of H5 | -0.000000 | 0.018742 | no |
| GEO_OPT_FIRE | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | 0.000169 | 0.015508 | no |
| GEO_OPT_FIRE | G4X6 | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: G4X6. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_FIRE | VIRTUAL_SITE | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: G3X3 VIRTUAL_SITE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_FIRE2 | COLLECTIVE | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: COLLECTIVE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_FIRE2 | HBONDS | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: HBONDS. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_FIRE2 | G3X3 | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: G3X3. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_FIRE2 | FIXED_ATOMS | applied | x of H5 | -0.000000 | 0.081020 | no |
| GEO_OPT_FIRE2 | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | -0.000863 | 0.133472 | no |
| GEO_OPT_FIRE2 | G4X6 | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: G4X6. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_FIRE2 | VIRTUAL_SITE | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: G3X3 VIRTUAL_SITE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_DIMER | COLLECTIVE | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: COLLECTIVE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_DIMER | HBONDS | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: HBONDS. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_DIMER | G3X3 | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: G3X3. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_DIMER | FIXED_ATOMS | applied | x of H5 | -0.000000 | 2.060744 | no |
| GEO_OPT_DIMER | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | 0.000169 | 2.950963 | no |
| GEO_OPT_DIMER | G4X6 | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: G4X6. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| GEO_OPT_DIMER | VIRTUAL_SITE | stops with the new message | GEO_OPT does not apply these MOTION/CONSTRAINT sections: G3X3 VIRTUAL_SITE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| CELL_OPT_BFGS | COLLECTIVE | stops with the new message | CELL_OPT does not apply these MOTION/CONSTRAINT sections: COLLECTIVE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| CELL_OPT_BFGS | HBONDS | stops with the new message | CELL_OPT does not apply these MOTION/CONSTRAINT sections: HBONDS. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| CELL_OPT_BFGS | G3X3 | stops with the new message | ELL_OPT does not apply these MOTION/CONSTRAINT sections: G3X3. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| CELL_OPT_BFGS | FIXED_ATOMS | applied | position of O1 | 0.000000 | 0.424661 | no |
| CELL_OPT_BFGS | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | 0.004594 | 0.552585 | no |
| CELL_OPT_BFGS | G4X6 | stops with the new message | ELL_OPT does not apply these MOTION/CONSTRAINT sections: G4X6. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| CELL_OPT_BFGS | VIRTUAL_SITE | stops with the new message | CELL_OPT does not apply these MOTION/CONSTRAINT sections: G3X3 VIRTUAL_SITE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| CELL_OPT_LBFGS | COLLECTIVE | stops with the new message | CELL_OPT does not apply these MOTION/CONSTRAINT sections: COLLECTIVE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| CELL_OPT_LBFGS | HBONDS | stops with the new message | CELL_OPT does not apply these MOTION/CONSTRAINT sections: HBONDS. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| CELL_OPT_LBFGS | G3X3 | stops with the new message | ELL_OPT does not apply these MOTION/CONSTRAINT sections: G3X3. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| CELL_OPT_LBFGS | FIXED_ATOMS | applied | position of O1 | 0.000000 | 0.428754 | no |
| CELL_OPT_LBFGS | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | -0.001244 | 0.555700 | no |
| CELL_OPT_LBFGS | G4X6 | stops with the new message | ELL_OPT does not apply these MOTION/CONSTRAINT sections: G4X6. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| CELL_OPT_LBFGS | VIRTUAL_SITE | stops with the new message | CELL_OPT does not apply these MOTION/CONSTRAINT sections: G3X3 VIRTUAL_SITE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| CELL_OPT_CG | COLLECTIVE | stops with the new message | CELL_OPT does not apply these MOTION/CONSTRAINT sections: COLLECTIVE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| CELL_OPT_CG | HBONDS | stops with the new message | CELL_OPT does not apply these MOTION/CONSTRAINT sections: HBONDS. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| CELL_OPT_CG | G3X3 | stops with the new message | ELL_OPT does not apply these MOTION/CONSTRAINT sections: G3X3. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| CELL_OPT_CG | FIXED_ATOMS | applied | x of H5 | -0.000000 | 0.416249 | no |
| CELL_OPT_CG | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | -0.000164 | 0.547025 | no |
| CELL_OPT_CG | G4X6 | stops with the new message | ELL_OPT does not apply these MOTION/CONSTRAINT sections: G4X6. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| CELL_OPT_CG | VIRTUAL_SITE | stops with the new message | CELL_OPT does not apply these MOTION/CONSTRAINT sections: G3X3 VIRTUAL_SITE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| CELL_OPT_FIRE | COLLECTIVE | stops with the new message | CELL_OPT does not apply these MOTION/CONSTRAINT sections: COLLECTIVE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| CELL_OPT_FIRE | HBONDS | stops with the new message | CELL_OPT does not apply these MOTION/CONSTRAINT sections: HBONDS. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| CELL_OPT_FIRE | G3X3 | stops with the new message | ELL_OPT does not apply these MOTION/CONSTRAINT sections: G3X3. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| CELL_OPT_FIRE | FIXED_ATOMS | applied | position of O1 | 0.000000 | 0.019668 | no |
| CELL_OPT_FIRE | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | 0.000092 | 0.017649 | no |
| CELL_OPT_FIRE | G4X6 | stops with the new message | ELL_OPT does not apply these MOTION/CONSTRAINT sections: G4X6. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| CELL_OPT_FIRE | VIRTUAL_SITE | stops with the new message | CELL_OPT does not apply these MOTION/CONSTRAINT sections: G3X3 VIRTUAL_SITE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| BAND_DIIS | COLLECTIVE | stops with the new message | BAND does not apply these MOTION/CONSTRAINT sections: COLLECTIVE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| BAND_DIIS | HBONDS | stops with the new message | BAND does not apply these MOTION/CONSTRAINT sections: HBONDS. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| BAND_DIIS | G3X3 | stops with the new message | BAND does not apply these MOTION/CONSTRAINT sections: G3X3. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| BAND_DIIS | FIXED_ATOMS | applied | x of H5 | -0.000000 | 0.072293 | no |
| BAND_DIIS | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | -0.001151 | 0.131078 | no |
| BAND_DIIS | G4X6 | stops with the new message | BAND does not apply these MOTION/CONSTRAINT sections: G4X6. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| BAND_DIIS | VIRTUAL_SITE | stops with the new message | BAND does not apply these MOTION/CONSTRAINT sections: G3X3 VIRTUAL_SITE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| BAND_MD | COLLECTIVE | stops with the new message | BAND does not apply these MOTION/CONSTRAINT sections: COLLECTIVE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| BAND_MD | HBONDS | stops with the new message | BAND does not apply these MOTION/CONSTRAINT sections: HBONDS. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| BAND_MD | G3X3 | stops with the new message | BAND does not apply these MOTION/CONSTRAINT sections: G3X3. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| BAND_MD | FIXED_ATOMS | ignored | x of H5 | 0.273093 | 0.146238 | no |
| BAND_MD | COLLECTIVE_with_RESTRAINT | partly | O1-O4 distance | 0.014362 | 0.270986 | no |
| BAND_MD | G4X6 | stops with the new message | BAND does not apply these MOTION/CONSTRAINT sections: G4X6. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| BAND_MD | VIRTUAL_SITE | stops with the new message | BAND does not apply these MOTION/CONSTRAINT sections: G3X3 VIRTUAL_SITE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| BAND_FIRE | COLLECTIVE | stops with the new message | BAND does not apply these MOTION/CONSTRAINT sections: COLLECTIVE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| BAND_FIRE | HBONDS | stops with the new message | BAND does not apply these MOTION/CONSTRAINT sections: HBONDS. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| BAND_FIRE | G3X3 | stops with the new message | BAND does not apply these MOTION/CONSTRAINT sections: G3X3. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| BAND_FIRE | FIXED_ATOMS | applied | x of H5 | -0.000000 | 0.021490 | no |
| BAND_FIRE | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | 0.000747 | 0.022179 | no |
| BAND_FIRE | G4X6 | stops with the new message | BAND does not apply these MOTION/CONSTRAINT sections: G4X6. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| BAND_FIRE | VIRTUAL_SITE | stops with the new message | BAND does not apply these MOTION/CONSTRAINT sections: G3X3 VIRTUAL_SITE. Use FIXED_ATOMS, molecular dynamics (RUN_TYPE MD) or a RESTRAINT subsection with a force constant K > 0 (possible for HBONDS, G3X3, G4X6 and COLLECTIVE). force_env_utils.F:695 |  |  |  |
| MC | COLLECTIVE | ignored | O1-O4 distance | -0.398837 | 0.398837 | yes |
| MC | HBONDS | applied | O4-H6 distance | -0.000000 | 0.095245 | no |
| MC | G3X3 | stops, other message | no message, exit code 139 |  |  |  |
| MC | FIXED_ATOMS | ignored | x of H5 | -0.743348 | 0.743348 | yes |
| MC | COLLECTIVE_with_RESTRAINT | applied | O1-O4 distance | 0.004364 | 0.398837 | no |
| VIBRATIONAL_ANALYSIS | COLLECTIVE | 12 modes (12 without), same | frequencies |  |  | yes |
| VIBRATIONAL_ANALYSIS | HBONDS | 12 modes (12 without), differ | frequencies |  |  | no |
| VIBRATIONAL_ANALYSIS | G3X3 | 12 modes (12 without), differ | frequencies |  |  | no |
| VIBRATIONAL_ANALYSIS | FIXED_ATOMS | 12 modes (12 without), differ | frequencies |  |  | no |
| VIBRATIONAL_ANALYSIS | COLLECTIVE_with_RESTRAINT | 12 modes (12 without), differ | frequencies |  |  | no |
| VIBRATIONAL_ANALYSIS | G4X6 | 18 modes (18 without), differ | frequencies |  |  | no |
| VIBRATIONAL_ANALYSIS | VIRTUAL_SITE | stops, also without the constraint | CPASSERT failed motion/vibrational_analysis.F:232 |  |  |  |
