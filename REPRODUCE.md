# Reproduce

Needs Python 3.8 or later. `screen/screen.py` uses only the Python standard library and makes no network calls.

## 1. Get this repository

```
git clone https://github.com/IAmPaddySham/afterstring-citation-screen.git
cd afterstring-citation-screen
```

## 2. Check the repository files

```
sha256sum -c SHA256SUMS
```

Every line should end in `OK`.

## 3. Download the pinned audit lists

The list files are not redistributed in this repository. Download them into a folder of your choice:

```
curl -L -o seeded_in_paper.csv https://blacklight.science/posts/papers-report-rng-data/data/seeded_in_paper.csv
curl -L -o europepmc_rng.csv https://metascienceobservatory.org/scaling-forensic-metascience/findings/projects/europepmc-rng/csv
curl -L -o retraction_watch.csv https://gitlab.com/crossref/retraction-watch-data/-/raw/8c267ace4798bc0fcb4a0d3ad66d65a70693e00a/retraction_watch.csv
```

## 4. Check the lists against the lock

```
sha256sum seeded_in_paper.csv europepmc_rng.csv retraction_watch.csv
cat AUDIT-SNAPSHOTS/sources.lock
```

Expected SHA-256 values:

| File | Bytes | SHA-256 |
|---|---|---|
| `seeded_in_paper.csv` | 460,963 | `d48fc53db7a45aca4b6594eccd140f08df842649cae5a968c128450f46f3e931` |
| `europepmc_rng.csv` | 1,400,208 | `e90e220799417f5d06abeb7db97992d330cf9474717626213bbdd65815b26164` |
| `retraction_watch.csv` | 69,032,736 | `dcd1c0479998815a155ec4df074760c3b38abaa829bdbb92429be49efa9fb634` |

If a list has changed since 17 December 2026, its hash differs and the script stops without reporting a screening result. In that case the result applies only to the pinned versions.

## 5. Run the screen

```
python3 screen/screen.py \
  --blacklight seeded_in_paper.csv \
  --metascience europepmc_rng.csv \
  --retraction-watch retraction_watch.csv
```

Expected result: the three snapshots match `sources.lock`; the positive control `10.1038/s41586-026-10464-0` is found at Blacklight row 194 and Metascience Observatory row 48; the negative controls (Shannon 1948 and Shumailov et al. 2024) have no RNG-list match; all 58 citations show no hit; the last line is `RESULT: PASS`; and the exit status is 0.

```
echo $?
```

## What the script checks

1. SHA-256 and byte count of each supplied list against `AUDIT-SNAPSHOTS/sources.lock`, then parsed row counts.
2. Positive control in both RNG lists.
3. Negative controls in both RNG lists.
4. Each row of `data/citations.csv` against Blacklight, the Metascience Observatory list and Retraction Watch, by normalized DOI, arXiv ID and exact normalized title.

The script screens the inventory in `data/citations.csv`. It does not crawl the corpus again. The inventory's public locations are listed in that file.

## Refresh of Tue 29 Dec 2026

Steps 1 to 5 above repeat the result of Thu 17 Dec 2026. On Tue 29 Dec 2026 the unversioned Blacklight and Metascience Observatory URLs no longer served the files pinned in `AUDIT-SNAPSHOTS/sources.lock` (`results/2026-12-29/list_delta_2026-12-29.json`), so step 5 needs copies saved earlier.

### A. Download the lists pinned on Tue 29 Dec 2026

```
curl -L -o seeded_in_paper_2026-12-29.csv https://blacklight.science/posts/papers-report-rng-data/data/seeded_in_paper.csv
curl -L -o europepmc_rng_2026-12-29.csv https://metascienceobservatory.org/scaling-forensic-metascience/findings/projects/europepmc-rng/csv
curl -L -o retraction_watch_2026-12-29.csv https://gitlab.com/crossref/retraction-watch-data/-/raw/8dba7893f97ff393b4920bb56395bc2cc54d3306/retraction_watch.csv
sha256sum seeded_in_paper_2026-12-29.csv europepmc_rng_2026-12-29.csv retraction_watch_2026-12-29.csv
```

Expected values (`AUDIT-SNAPSHOTS/sources_2026-12-29.lock`):

| List | Records | Bytes | SHA-256 |
|---|---|---|---|
| Blacklight | 500 | 466,414 | `5b4047ad63c903051d7467da4588004873b3ce424a8be634a8fa9a114dc52c7d` |
| Metascience Observatory | 567 | 2,192,764 | `09bc4a90100b5ba64f2020f337a34a24344228ba9d0ffedf6ec97efe8de70551` |
| Crossref / Retraction Watch, commit `8dba7893f97ff393b4920bb56395bc2cc54d3306` | 75,022 | 69,266,797 | `af6c0d02c4ad8cc617ed6445fb385183505ffeba05ca131e8840cfa6aa3bf777` |

If a list has changed again, the snapshot check stops the run.

### B. Run the screen through the wrapper

```
python3 -B screen/screen_wrapper_2026-12-29.py \
  --lock AUDIT-SNAPSHOTS/sources_2026-12-29.lock \
  --citations data/citations.csv \
  --blacklight seeded_in_paper_2026-12-29.csv \
  --metascience europepmc_rng_2026-12-29.csv \
  --retraction-watch retraction_watch_2026-12-29.csv
```

`screen/screen_wrapper_2026-12-29.py` loads the unmodified `screen/screen.py` and replaces only the lock path and the citation path. The output still prints the labels `AUDIT-SNAPSHOTS/sources.lock` and `data/citations.csv`; the three `#` lines at the top name the files actually used.

Expected result: the three snapshots match the dated lock; the positive control is at Blacklight row 194 and Metascience Observatory row 76; both negative controls pass; all 58 citations show no hit; the last line is `RESULT: PASS`; and the exit status is 0. The output should equal `results/2026-12-29/step2_screen58_current_2026-12-29.txt`.

### C. Screen the rows found on Tue 29 Dec 2026

Repeat step B with each `--citations` file below. The saved outputs end with an added `exit=N` line.

| `--citations` | Saved output | Expected |
|---|---|---|
| `results/2026-12-29/step4_new_citations_2026-12-29.csv` | `results/2026-12-29/step4_screen_new_citations_2026-12-29.txt` | 5 rows, 0 hits, `RESULT: PASS`, exit 0 |
| `results/2026-12-29/step4_recurring_citations_2026-12-29.csv` | `results/2026-12-29/step4_screen_recurring_citations_2026-12-29.txt` | 9 rows, 0 hits, `RESULT: PASS`, exit 0 |
| `results/2026-12-29/step4_excluded_self_references.csv` | `results/2026-12-29/step4_screen_excluded_self_references.txt` | `RESULT: FAIL (RNG-list hit)`, exit 1. Expected: row X001 is the screen's own positive control. |

### D. Check the wrapper against the 17 Dec lock

With the lists of Thu 17 Dec 2026 and `--lock AUDIT-SNAPSHOTS/sources.lock --citations data/citations.csv`, the output below the three header lines equals `results/2026-12-29/step1_reproduce_2026-12-17.txt` (`results/2026-12-29/step2_wrapper_selftest_pinned.txt`).

### What is not repeated offline

The registry checks and the corpus scan are recorded in `results/2026-12-29/step3_registry.json` and `results/2026-12-29/step4_inventory.json`. The scripts for those steps are not in this repository (`paper/DELTA_REPORT_2026-12-29.md`, section 8).
