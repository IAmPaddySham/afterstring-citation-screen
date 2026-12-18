# Afterstring public citation screen

**Date:** 17 December 2026
**Subject:** External academic citations in the Afterstring public corpus
**Result:** 0 flagged on the RNG-data lists / 0 retractions or expressions of concern / 0 modules isolated
**Disclosure:** one cited paper carries a publisher Author Correction (αᵢ → βᵢ), described below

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
