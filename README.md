# Spectral instability and the exact number of growing modes of Gross-Pitaevskii vortices of degree two, three and four

Michaël Perreault (ORCID 0009-0003-0017-7658), Independent researcher.

Version 1.0.1, 2026-12-26.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25643728.svg)](https://doi.org/10.5281/zenodo.25643728)

## Main results

The vortices of degree d = 2, 3 and 4 of the Gross-Pitaevskii equation on the whole plane are spectrally unstable, and the number of growing modes is exactly 1, 3 and 6. The counts by angular channel are

| d | channels m | growing modes |
|:--|:--|:--|
| 2 | 2 | 1 |
| 3 | 2, 3, 4 | 1, 1, 1 |
| 4 | 2, 3, 4, 5, 6 | 1, 1, 2, 1, 1 |

Nine of the ten modes are located in certified discs of radius below 3.6e-7. For d = 3 the fastest is in the channel m = 2, near 0.2870033 + 0.0021888 i.

The proof is computer assisted. The result is about the linearized equation only, and nonlinear instability is not proved. For the mode d = 4, m = 6 existence and uniqueness are proved but its position is only numerical. No independent mathematician has checked the proof.

## Contents

- `paper.md`, `gross-pitaevskii-higher-degree-vortex-growing-modes.pdf`: the paper.
- `intro/`: an introduction for general readers.
- `code/`, `logs/`: the programs and their recorded output.
- `figures/`: the figures and the script that draws them.
- `PROVENANCE.md`: the timeline and the authorship.

## Verification

With gcc and Python 3 with mpmath, from this folder:

```
sha256sum -c SHA256SUMS
bash code/run_checks.sh first out
bash code/run_checks.sh red out
bash code/run_checks.sh second out
```

## Licenses

The paper, introduction and figures are under CC BY 4.0 (`LICENSE-paper.md`). The code is under the MIT license (`LICENSE`).
