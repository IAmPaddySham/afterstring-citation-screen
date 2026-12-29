# Changelog

## 2026-12-29

- Dated refresh of the citation screen. Reasons are in `README.md`, "Why this refresh".
- Adds `AUDIT-SNAPSHOTS/sources_2026-12-29.lock` beside the unchanged `AUDIT-SNAPSHOTS/sources.lock`: Blacklight (500 papers), Metascience Observatory (567 rows) and Retraction Watch (75,022 rows).
- Adds `screen/screen_wrapper_2026-12-29.py`, which runs the unmodified `screen/screen.py` with a chosen lock and citation file.
- Adds `paper/DELTA_REPORT_2026-12-29.md` and the outputs in `results/2026-12-29/`.
- Records the result: the 17 Dec 2026 run reproduces; the same 58 works have 0 RNG-list matches and 0 retractions or expressions of concern against the lists of 29 Dec 2026; 5 new title-only works have 0 hits; no module is isolated.
- Adds a dated section to `README.md` and `REPRODUCE.md` and regenerates `SHA256SUMS`. All other 17 Dec 2026 files are unchanged.

## 1.0.0 (2026-12-17)

- First release of the Afterstring public citation screen inspection package.
- Pins the Blacklight (500 papers), Metascience Observatory (412 rows) and Retraction Watch (74,800 rows) lists in `AUDIT-SNAPSHOTS/sources.lock`, without redistributing the list files.
- Adds the citation inventory (`data/citations.csv`, 58 rows), the screening table (`data/screening_results.csv`), the scope table (`data/scope.csv`) and an empty containment list (`data/containment.csv`).
- Adds the offline matcher `screen/screen.py` with snapshot checks, a positive control and two negative controls.
- Records the result: 0 RNG-list matches, 0 retractions or expressions of concern, 0 modules isolated; one publisher Author Correction disclosed (Shumailov et al. 2024, correction of 21 March 2025).
- Adds the Service Bulletin text (`SERVICE_BULLETIN.md`) and the standard release documents.
