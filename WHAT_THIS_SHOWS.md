# What this shows

## Claims supported

1. None of the 58 cited works in `data/citations.csv` matches the pinned Blacklight list (500 papers) or the pinned Metascience Observatory list (412 rows), by normalized DOI, arXiv ID or exact normalized title. `screen/screen.py` repeats this join offline.
2. None of those works is recorded as a retraction or an expression of concern in the pinned Retraction Watch CSV (74,800 rows).
3. The join works: the positive control https://doi.org/10.1038/s41586-026-10464-0 is found at Blacklight row 194 and Metascience Observatory row 48 (header counted as row 1).
4. One cited paper, Shumailov et al. (2024), https://doi.org/10.1038/s41586-024-07566-y, carries a publisher Author Correction, https://doi.org/10.1038/s41586-025-08905-3 (21 March 2025), which changes αᵢ to βᵢ in one sentence.
5. The containment list is empty (`data/containment.csv`).

## Claims not made

- This is a **citation screen** of external academic references. It is not an audit of Afterstring's own numbers, results or claims.
- "No match" means no match against the pinned lists and the surfaces screened. It is not a clearance of every public surface (`KNOWN_ISSUES.md`).
- "No update found in Crossref metadata" means none was recorded there. It is not proof that a work was never retracted.
- A listing on either RNG-data list is a statistical flag. Blacklight states that it makes no claims about intent (https://blacklight.science/posts/papers-report-rng-data).
- Works cited by title only are screened by exact title. Surname-only mentions, with no identifier and no full title, are not caught by this method.
