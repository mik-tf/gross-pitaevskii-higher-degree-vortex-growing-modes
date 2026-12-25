# Provenance

How this paper came to be, with dates.

## Timeline

| Date | Step | Record |
|:--|:--|:--|
| 2026-12-24 | The degree-two paper is completed; it leaves other channels and degrees open. | https://doi.org/10.5281/zenodo.25619370 |
| 2026-12-25 | Literature check, choice of the count as the main statement. | literature check record (private) |
| 2026-12-25 | Interval program, 29 jobs certified, same output at -O0, -O2 and -O3. | `logs/certifier_output.txt`, `code/build_record.txt` |
| 2026-12-25 | Seventeen damaged copies, all caught. | `logs/red_tests.txt` |
| 2026-12-25 | Second program in mpmath. Its first full run reported 8 violations at degree four. The cause was an undetected failure of the amplitude solver in that script. The script was corrected; the interval program and its log were not changed. The rerun reports 25 checks and 0 violations. | `logs/crosscheck_mpmath.txt` |
| 2026-12-25 | Manuscript, introduction and figures. | `paper.md`, `intro/intro.md` |
| 2026-12-25 | Bibliography and prose refinements (added Jonsson-Ovchinnikov-Sigal-Ting and Kawaguchi-Ohmi, conditional framing for Rens, full compiler flags, bisection note for real-line cover, build-script path cleanup); PDFs rebuilt and all checks re-verified. | `paper.md`, `intro/intro.md`, `code/run_checks.sh`, `SHA256SUMS` |

## Authorship

Michaël Perreault (ORCID 0009-0003-0017-7658) is the sole named author and directs the work. AI tools were used as stated in the section "Use of AI" of the paper. The author has not yet recorded an approval of this version.

## Open points

- No independent mathematician has checked the proof.
- Independent AI referee verification completed; awaiting author review before release.
- No DOI and no public repository exist yet.
