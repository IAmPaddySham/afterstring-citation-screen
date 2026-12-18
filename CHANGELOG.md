# Changelog

## 1.0.0 (2026-12-17)

- First release of the Afterstring public citation screen inspection package.
- Pins the Blacklight (500 papers), Metascience Observatory (412 rows) and Retraction Watch (74,800 rows) lists in `AUDIT-SNAPSHOTS/sources.lock`, without redistributing the list files.
- Adds the citation inventory (`data/citations.csv`, 58 rows), the screening table (`data/screening_results.csv`), the scope table (`data/scope.csv`) and an empty containment list (`data/containment.csv`).
- Adds the offline matcher `screen/screen.py` with snapshot checks, a positive control and two negative controls.
- Records the result: 0 RNG-list matches, 0 retractions or expressions of concern, 0 modules isolated; one publisher Author Correction disclosed (Shumailov et al. 2024, correction of 21 March 2025).
- Adds the Service Bulletin text (`SERVICE_BULLETIN.md`) and the standard release documents.
