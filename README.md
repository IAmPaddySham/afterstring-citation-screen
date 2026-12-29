# Afterstring public citation screen

**Date:** 17 December 2026
**Subject:** External academic citations in the Afterstring public corpus
**Result:** 0 flagged on the RNG-data lists / 0 retractions or expressions of concern / 0 modules isolated
**Disclosure:** one cited paper carries a publisher Author Correction (αᵢ → βᵢ), described below

## Refresh of Tue 29 Dec 2026

**Result:** 0 flagged on the RNG-data lists / 0 retractions or expressions of concern / 0 modules isolated, for the same 58 works against the lists of Tue 29 Dec 2026 and for the 5 new title-only works found since Thu 17 Dec 2026 (`paper/DELTA_REPORT_2026-12-29.md`). The sections after this one are the unchanged text of Thu 17 Dec 2026.

### Plain readings

**Aviation / manufacturing.** *(interpretation)* This is a repeat incoming inspection. The gauge was checked against the reference lot of Thu 17 Dec 2026 and gave the same reading. The same 58 parts passed against the updated supplier defect bulletins, and the material received since then passed too. A clean inspection covers only the parts and bulletins inspected. This analogy is not a certification.

**Native Afterstring 1/0 ("to stay").** *(interpretation)* The record was looked at again and nothing in the places checked asks to be held back. Permit ≠ Decide: a PASS from the script is a reading, not a decision. Paddy Sham holds the 1/0.

### Why this refresh

1. **Occasion.** On Mon 28 Dec 2026 at 3:53 PM PST, Paddy Sham replied to a post by the NIH Director (https://x.com/NIHDirector_Jay/status/2137653554777096649) on "possible cases of fraud, misconduct, and faulty data in published scientific research": "Behind every falsified dataset are patients who said yes because they trusted the record." (https://x.com/i_am_Paddy_Sham/status/2137698506009899324).
2. **Decision to re-check.** On Mon 28 Dec 2026, Paddy Sham chose a bounded re-check.
3. **The source lists changed after Thu 17 Dec 2026.** Retraction Watch added 222 records (74,800 to 75,022). The Metascience Observatory list added 157 DOIs and removed 2 (412 to 567). The Blacklight file changed while listing the same 500 papers (`results/2026-12-29/list_delta_2026-12-29.json`). The 17 Dec result "applies only to the pinned versions" once a list has changed (`REPRODUCE.md`, step 4).
4. **The public corpus grew after Thu 17 Dec 2026.** Three public repositories were added: https://github.com/IAmPaddySham/afterstring-flight-recorder-m46, https://github.com/IAmPaddySham/afterstring-governor-m45 and https://github.com/IAmPaddySham/afterstring-defect-deferral-registry. In the older repositories, 2 branch tips moved and 3 branches were added. The onebyzero.io sitemap gained 86 URLs, and 179 X posts, 7 of them X Articles, followed the earlier screen (`results/2026-12-29/step4_inventory.json`; earlier branch tips in `SOURCES.md`).

### What the re-check found

- The result of Thu 17 Dec 2026 reproduces: 58 works, 0 hits, `RESULT: PASS` (`results/2026-12-29/step1_reproduce_2026-12-17.txt`).
- The same 58 works against the lists of Tue 29 Dec 2026: 0 RNG-list hits and 0 retractions or expressions of concern (`results/2026-12-29/step2_screen58_current_2026-12-29.txt`).
- Crossref, DataCite and arXiv answered all 18 requests. The only update is the Author Correction already disclosed for Shumailov et al. 2024 (`results/2026-12-29/step3_registry.json`). One cited arXiv paper, 2608.27443, moved from v2 to v3 (`results/2026-12-29/step3_arxiv_version_compare.json`).
- The new corpus adds no new arXiv ID or research DOI (`results/2026-12-29/step4_inventory.json`). Five new research posts were screened by title, with 0 hits (`results/2026-12-29/step4_screen_new_citations_2026-12-29.txt`).
- `data/containment.csv` is unchanged and holds only its header row.

### Lists pinned on Tue 29 Dec 2026

`AUDIT-SNAPSHOTS/sources_2026-12-29.lock` records the URLs and these values. The list files are not redistributed here.

| List | Records | Bytes | SHA-256 |
|---|---|---|---|
| Blacklight | 500 | 466,414 | `5b4047ad63c903051d7467da4588004873b3ce424a8be634a8fa9a114dc52c7d` |
| Metascience Observatory | 567 | 2,192,764 | `09bc4a90100b5ba64f2020f337a34a24344228ba9d0ffedf6ec97efe8de70551` |
| Crossref / Retraction Watch, commit `8dba7893f97ff393b4920bb56395bc2cc54d3306` | 75,022 | 69,266,797 | `af6c0d02c4ad8cc617ed6445fb385183505ffeba05ca131e8840cfa6aa3bf777` |

```
python3 -B screen/screen_wrapper_2026-12-29.py \
  --lock AUDIT-SNAPSHOTS/sources_2026-12-29.lock \
  --citations data/citations.csv \
  --blacklight seeded_in_paper_2026-12-29.csv \
  --metascience europepmc_rng_2026-12-29.csv \
  --retraction-watch retraction_watch_2026-12-29.csv
```

`REPRODUCE.md` gives the full steps.

### Files added

| Path | Contents |
|---|---|
| `paper/DELTA_REPORT_2026-12-29.md` | Delta report: method, results, limits and how each file was prepared |
| `AUDIT-SNAPSHOTS/sources_2026-12-29.lock` | Dated lock for the lists of Tue 29 Dec 2026 |
| `screen/screen_wrapper_2026-12-29.py` | Wrapper that runs the unmodified `screen/screen.py` with a chosen lock and citation file |
| `results/2026-12-29/` | Outputs, new citation rows, registry results and inventory of the re-check |

### Limits of the re-check

Only material new or changed since Thu 17 Dec 2026 was scanned. Works cited without an identifier were found by keyword search and can be missed. This was a single pass with no independent review seat (`paper/DELTA_REPORT_2026-12-29.md`, section 6). The gaps in `KNOWN_ISSUES.md` for the earlier corpus remain.

## What this repository is

This repository is the inspection package for a citation screen of the Afterstring public corpus. It lets anyone check, offline and with the Python standard library only, whether any academic work cited in the public corpus appears on two December 2026 RNG-data audit lists or in the Retraction Watch database.

The corpus screened is:

- the 7 public GitHub repositories under https://github.com/IAmPaddySham, across all 16 branch tips (2,020 file occurrences, 2,018 of them text);
- the public site https://onebyzero.io;
- public X Articles under https://x.com/i_am_Paddy_Sham.

`data/scope.csv` lists each branch tip with its commit, and the coverage of the site and X.

## Result

- **RNG-data lists:** 0 of the 58 cited works in `data/citations.csv` match the Blacklight list or the Metascience Observatory list, by DOI, arXiv ID or exact title.
- **Retractions and expressions of concern:** 0 found in the Retraction Watch database for these works.
- **Containment:** `data/containment.csv` holds only its header row. No Afterstring module, file or post is isolated for repair.

## Disclosure: one publisher correction

Shumailov et al., "AI models collapse when trained on recursively generated data", *Nature* 631 (2024), https://doi.org/10.1038/s41586-024-07566-y, is cited in https://github.com/IAmPaddySham/afterstring-model-collapse-toy (`SOURCES.md` and `paper/PREPRINT.md`) and on https://www.onebyzero.io/blog/a-toy-model-learning-from-its-own-echo-a-little-reality-helped-it-wasnt-enough-release-is-also-love-.

Crossref records an Author Correction against it: https://doi.org/10.1038/s41586-025-08905-3, published 21 March 2025. The correction (https://www.nature.com/articles/s41586-025-08905-3) states that in the "Theoretical intuition" section, the text "For the mathematical models to come, we consider αi = γi = 0" should have read "βi = γi = 0".

The correction changes one symbol in one sentence. It is not a retraction or an expression of concern, the paper is on neither RNG-data list, and it does not trigger containment.

## Pinned audit lists

The third-party list files are not redistributed here. `AUDIT-SNAPSHOTS/sources.lock` records each list's URL, byte count, row count and SHA-256, and `screen/screen.py` checks downloaded copies against it.

| List | Records | SHA-256 |
|---|---|---|
| Blacklight, `seeded_in_paper.csv` (https://blacklight.science/posts/papers-report-rng-data/data/seeded_in_paper.csv) | 500 | `d48fc53db7a45aca4b6594eccd140f08df842649cae5a968c128450f46f3e931` |
| Metascience Observatory, Europe PMC RNG audit CSV (https://metascienceobservatory.org/scaling-forensic-metascience/findings/projects/europepmc-rng/csv) | 412 | `e90e220799417f5d06abeb7db97992d330cf9474717626213bbdd65815b26164` |
| Crossref / Retraction Watch CSV, pinned commit (https://gitlab.com/crossref/retraction-watch-data/-/raw/8c267ace4798bc0fcb4a0d3ad66d65a70693e00a/retraction_watch.csv) | 74,800 | `dcd1c0479998815a155ec4df074760c3b38abaa829bdbb92429be49efa9fb634` |

## Quickstart

Download the three lists from the URLs above, then run from the repository root:

```
python3 screen/screen.py \
  --blacklight seeded_in_paper.csv \
  --metascience europepmc_rng.csv \
  --retraction-watch retraction_watch.csv
```

The script checks the snapshots against `sources.lock`, runs a positive control (https://doi.org/10.1038/s41586-026-10464-0, found at Blacklight row 194 and Metascience Observatory row 48, header counted as row 1), runs negative controls (Shannon 1948 and Shumailov et al. 2024, no RNG-list match), and joins `data/citations.csv` against all three lists. It exits 0 only if every check passes. See `REPRODUCE.md`.

## Repository map

| Path | Contents |
|---|---|
| `README.md` | This overview |
| `paper/EXECUTIVE_SUMMARY.md` | Plain-language reading, why the screen was run, abstract |
| `SERVICE_BULLETIN.md` | The Service Bulletin text for the public X Article |
| `SOURCES.md` | Audit lists, registries and corpus surfaces, with URLs, commits and hashes |
| `WHAT_THIS_SHOWS.md` | Claims supported, and claims not made |
| `KNOWN_ISSUES.md` | Coverage limits |
| `DEVIATIONS.md` | Differences between review passes and the final method |
| `GOVERNANCE.md` | Decision authority and the containment-for-repair rule |
| `REPRODUCE.md` | Exact steps to repeat the screen |
| `CHANGELOG.md` | Dated record |
| `CITATION.cff` | Citation metadata |
| `NOTICE`, `LICENSE`, `LICENSE-DOCS` | Copyright and licences |
| `SHA256SUMS` | SHA-256 of every file in this repository |
| `AUDIT-SNAPSHOTS/sources.lock` | Pinned list URLs, sizes, row counts and hashes |
| `data/scope.csv` | Corpus surfaces screened |
| `data/citations.csv` | Citation inventory with public locations |
| `data/screening_results.csv` | Per-citation screening status |
| `data/containment.csv` | Containment list (header only) |
| `screen/screen.py` | Offline matcher |

## Limits

This is a citation screen of external references, not an audit of Afterstring's own numbers. X-only short posts, Instagram and PubPeer were not fully screened, and part of the live onebyzero.io crawl was rate-limited. `KNOWN_ISSUES.md` gives the full list.

Blacklight states: "We don't know how these numbers came to be in each paper, and we make no claims about intent." (https://blacklight.science/posts/papers-report-rng-data)

## Licence

Code (`screen/screen.py`) is licensed under the Apache License 2.0 (`LICENSE`). Documents and data are licensed under Creative Commons Attribution 4.0 International (`LICENSE-DOCS`). See `NOTICE`.
