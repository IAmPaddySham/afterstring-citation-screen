# Executive summary — Afterstring public citation screen

**17 December 2026. Result: 0 flagged on the RNG-data lists, 0 retractions or expressions of concern, 0 modules isolated. One publisher correction disclosed.**

## Plain-language reading

*Reading aid only, not normative. If this reading and the technical text below disagree, the technical text governs.*

Think of this as a supply-chain check on the parts list: before an aircraft is signed off, maintenance checks every part number on the build sheet against the latest airworthiness notices. In December 2026 two public audits, Blacklight (https://blacklight.science/posts/papers-report-rng-data) and the Metascience Observatory (https://metascienceobservatory.org/scaling-forensic-metascience/findings/projects/europepmc-rng/csv), listed published papers whose reported "measured" data match the output of standard random number generators. The Afterstring public corpus was checked to see whether any of its cited papers are on those lists or carry a retraction. Four independent review passes each returned zero matches, and the reproducible check in this repository returns zero matches for all 58 cited works in `data/citations.csv`. One cited paper, Shumailov et al. (2024) in *Nature* (https://doi.org/10.1038/s41586-024-07566-y), carries a 21 March 2025 Author Correction (https://doi.org/10.1038/s41586-025-08905-3) that fixes one symbol in one sentence, changing αᵢ to βᵢ; that correction is not a retraction. No Afterstring module is on the containment list (`data/containment.csv`). The check is not complete for every surface: X-only short posts, Instagram and PubPeer were not fully screened, and part of the live onebyzero.io crawl was rate-limited (`KNOWN_ISSUES.md`). So "zero hits" means zero hits on the surfaces and lists that were screened, not a clearance of the whole public corpus.

## Why this screen was run

1. **The December 2026 RNG-data audits.** Blacklight published a list of 500 papers, and the Metascience Observatory published a Europe PMC RNG audit whose CSV holds 412 rows. Both lists flag papers whose reported data match standard random number generator output.
2. **Supply-chain hygiene.** A body of work that cites outside papers depends on those papers the way an aircraft depends on its parts. The screen checks every academic paper, preprint, DOI or named study linked or mentioned in the Afterstring public corpus against both lists and against retraction records.
3. **Containment-for-repair discipline.** If any finding surfaces, the affected Afterstring module or modules are isolated and contained for repair before any edit or re-release, only on Paddy Sham's decision. The screen therefore keeps a containment list even when it is empty (`GOVERNANCE.md`).
4. **Public inspection.** The result is published with the pinned list hashes, the inventory and a script so that anyone can repeat it.

## Abstract

**Scope.** The 7 public GitHub repositories under https://github.com/IAmPaddySham across all 16 branch tips, the public site https://onebyzero.io, and public X Articles under https://x.com/i_am_Paddy_Sham (`data/scope.csv`).

**Method.** External identifiers were collected with their public locations: 35 arXiv IDs, 9 DOIs and 14 works cited by title only, 58 rows in all (`data/citations.csv`). Each row was joined against the pinned Blacklight CSV (500 papers), the Metascience Observatory CSV (412 rows) and the Retraction Watch CSV (74,800 rows) by normalized DOI, arXiv ID and exact normalized title. arXiv records were checked for withdrawal notices. Crossref update records were checked, forward and reverse, for the journal DOIs. A positive control confirmed that the join finds a listed paper.

**Result.** 0 matches on either RNG-data list, 0 retractions or expressions of concern in Retraction Watch, and an empty containment list (`data/screening_results.csv`, `data/containment.csv`).

**Disclosure.** Shumailov et al. (2024), https://doi.org/10.1038/s41586-024-07566-y, carries the publisher Author Correction https://doi.org/10.1038/s41586-025-08905-3 of 21 March 2025, which changes αᵢ to βᵢ in one sentence of the "Theoretical intuition" section (https://www.nature.com/articles/s41586-025-08905-3). It is not a retraction or an expression of concern and does not trigger containment.

**Limits.** See `KNOWN_ISSUES.md`. This is a citation screen, not an audit of Afterstring's own numbers. Blacklight makes no claim about intent.
