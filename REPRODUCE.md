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
