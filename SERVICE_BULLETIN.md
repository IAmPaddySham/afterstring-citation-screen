# Service Bulletin: Afterstring Public Citation Screening — RNG-Data Audits and Retraction Checks

**Bulletin date:** 17 December 2026
**Subject:** External academic citations in the Afterstring public corpus
**Corpus scope:** Public GitHub repositories under https://github.com/IAmPaddySham (7 repositories, 16 branch tips), the public site https://onebyzero.io, and public X Articles under @i_am_Paddy_Sham
**Status:** 0 Flagged / 0 Retracted / 0 Modules Isolated

---

## 1. Why this bulletin exists

In December 2026, two public research-integrity audits listed published papers whose reported "measured" data match the output of standard random number generators: Blacklight (https://blacklight.science/posts/papers-report-rng-data) and the Metascience Observatory (https://metascienceobservatory.org/scaling-forensic-metascience/findings/projects/europepmc-rng/csv).

A body of work that cites outside papers depends on those papers the way an aircraft depends on its parts. This bulletin reports a supply-chain check: every academic paper, preprint, DOI or named study linked or mentioned in the Afterstring public corpus was screened against both lists and against retraction records.

## 2. Pinned audit lists

Each list was saved and hashed, so anyone can confirm they are checking against the same bytes.

| List | Records | SHA-256 of saved file |
|---|---|---|
| Blacklight, `seeded_in_paper.csv` (https://blacklight.science/posts/papers-report-rng-data/data/seeded_in_paper.csv) | 500 papers | `d48fc53db7a45aca4b6594eccd140f08df842649cae5a968c128450f46f3e931` |
| Metascience Observatory, Europe PMC RNG audit CSV (https://metascienceobservatory.org/scaling-forensic-metascience/findings/projects/europepmc-rng/csv) | 412 rows (409 main, 3 minor) | `e90e220799417f5d06abeb7db97992d330cf9474717626213bbdd65815b26164` |
| Crossref / Retraction Watch CSV, pinned commit (https://gitlab.com/crossref/retraction-watch-data/-/raw/8c267ace4798bc0fcb4a0d3ad66d65a70693e00a/retraction_watch.csv) | 74,800 rows | `dcd1c0479998815a155ec4df074760c3b38abaa829bdbb92429be49efa9fb634` |

The two RNG lists together hold 741 distinct DOIs, with 171 DOIs on both lists, and 744 distinct titles.

## 3. Method

Every external identifier in the corpus — DOI, arXiv ID, journal link, or named study — was collected with its public location. Each identifier was joined to the pinned lists by exact, case-folded DOI and by arXiv ID; arXiv records were checked for withdrawal status and, where a journal DOI exists, mapped to it; titles were compared exactly and by fuzzy match against all 744 flagged titles; journal DOIs were checked on Crossref for corrections, retractions and expressions of concern, both on the work record and by reverse update lookup, and against the Retraction Watch CSV. A positive control, DOI https://doi.org/10.1038/s41586-026-10464-0, confirmed that the join finds a listed paper: it sits at row 194 of the Blacklight CSV and row 48 of the Metascience Observatory CSV (header counted as row 1). Four independent reviewers ran the screen, and all four returned the same result.

## 4. Result and containment status

- **RNG-data lists:** 0 cited works matched the Blacklight list or the Metascience Observatory list.
- **Retractions and expressions of concern:** 0 found in the Retraction Watch CSV or in the Crossref update records checked.
- **Containment:** the containment list is empty. No Afterstring module, file or post is isolated for repair.

## 5. Disclosure: one publisher correction

One cited paper carries a publisher correction. Shumailov et al., "AI models collapse when trained on recursively generated data", *Nature* 631 (2024), https://doi.org/10.1038/s41586-024-07566-y, is cited in the model-collapse repository (https://github.com/IAmPaddySham/afterstring-model-collapse-toy, `SOURCES.md` and `paper/PREPRINT.md`) and in the onebyzero.io post https://www.onebyzero.io/blog/a-toy-model-learning-from-its-own-echo-a-little-reality-helped-it-wasnt-enough-release-is-also-love-.

Crossref records an Author Correction against it: https://doi.org/10.1038/s41586-025-08905-3, published 21 March 2025. The correction states that in the "Theoretical intuition" section, the text "For the mathematical models to come, we consider αi = γi = 0" should have read "βi = γi = 0" (https://www.nature.com/articles/s41586-025-08905-3).

The correction changes one symbol in one sentence. It is not a retraction or an expression of concern, the paper is on neither RNG-data list, and the correction does not trigger containment.

## 6. Scope and honest limits

- **A citation screen, not a self-audit.** This bulletin screens the external academic references cited in the Afterstring public corpus. It is not an audit of Afterstring's own numbers or results.
- **No claim of intent.** Blacklight states: "We don't know how these numbers came to be in each paper, and we make no claims about intent. Some may be placeholders that were never replaced, or simulations whose description was left out." (https://blacklight.science/posts/papers-report-rng-data). A listing on either RNG-data list is a statistical flag, not a finding of intent or fraud.
- **X-only short posts** were not exhaustively screened; they are not deterministically crawlable in full, and one review pass received no post text from first-party X.
- **onebyzero.io live crawl:** one review pass received HTTP 429 (rate-limited) responses for 590 sitemap URLs; other passes used a saved copy of the site.
- **Crossref:** 29 individual Crossref update lookups returned HTTP 429 in one review pass. "No update found in Crossref metadata" means none was recorded there; it is not proof that a work was never retracted.
- **PubPeer** was not queried paper by paper through an API.
- **Instagram** is outside the scope of this first phase.
- **Zenodo software DOI** https://doi.org/10.5281/zenodo.10866595, cited as the code for the model-collapse papers, is registered with DataCite rather than Crossref; its DataCite record lists it as software, "Public code for Model Collapse".
- **Older commits, images and linked media** outside the repository branch tips were not scanned.

For these reasons, "0 flagged" describes the surfaces and lists screened, as listed above.

## 7. Inspection package

The method, pinned list hashes, citation inventory and screening table are laid out for independent checking in the GitHub inspection package: https://github.com/IAmPaddySham/afterstring-citation-screen

---

*Afterstring. Release is also Love →∞❤️*
