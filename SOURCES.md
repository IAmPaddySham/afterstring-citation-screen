# Sources

All sources were retrieved on 17 December 2026 (PST).

## Audit lists

| List | URL | Bytes | Parsed rows (header excluded) | SHA-256 |
|---|---|---|---|---|
| Blacklight RNG-data list, `seeded_in_paper.csv` | https://blacklight.science/posts/papers-report-rng-data/data/seeded_in_paper.csv | 460,963 | 500 | `d48fc53db7a45aca4b6594eccd140f08df842649cae5a968c128450f46f3e931` |
| Metascience Observatory Europe PMC RNG audit CSV | https://metascienceobservatory.org/scaling-forensic-metascience/findings/projects/europepmc-rng/csv | 1,400,208 | 412 (409 main, 3 minor) | `e90e220799417f5d06abeb7db97992d330cf9474717626213bbdd65815b26164` |
| Crossref / Retraction Watch CSV, pinned commit `8c267ace4798bc0fcb4a0d3ad66d65a70693e00a` | https://gitlab.com/crossref/retraction-watch-data/-/raw/8c267ace4798bc0fcb4a0d3ad66d65a70693e00a/retraction_watch.csv | 69,032,736 | 74,800 | `dcd1c0479998815a155ec4df074760c3b38abaa829bdbb92429be49efa9fb634` |

The same values are recorded in `AUDIT-SNAPSHOTS/sources.lock`. The list files themselves are not redistributed in this repository.

The Blacklight paper DOIs (500) and the Metascience Observatory DOIs (412) form 741 distinct DOIs, with 171 on both lists, and 744 distinct titles.

Blacklight's post (https://blacklight.science/posts/papers-report-rng-data) states:

> We don't know how these numbers came to be in each paper, and we make no claims about intent. Some may be placeholders that were never replaced, or simulations whose description was left out.

## Registries

- Crossref REST API, work records and reverse update lookups: https://api.crossref.org/works/
- Crossref documentation on Retraction Watch data: https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/
- arXiv API: https://export.arxiv.org/api/query
- DataCite API, for the Zenodo software DOI: https://api.datacite.org/dois/10.5281/zenodo.10866595
- Nature Author Correction page: https://www.nature.com/articles/s41586-025-08905-3

## Corpus surfaces

| Repository | Branch | Commit |
|---|---|---|
| https://github.com/IAmPaddySham/Afterstring | housekeeping-2026-10-14 | `fc4f9a989ee519e918436a45e0a25bf306e8a6ec` |
| https://github.com/IAmPaddySham/Afterstring | lite-public-2026-08-19 | `8b22b99df0afbab9036f0b9860e1962343dc3df5` |
| https://github.com/IAmPaddySham/Afterstring | main | `0da023b160dd5cade5f752761a4e1d3d05742762` |
| https://github.com/IAmPaddySham/Afterstring | papers-relational-attractor-2026-10-14 | `1ca384d9ca689e6f0ad294c614fae9b158dcb54c` |
| https://github.com/IAmPaddySham/Afterstring | update-2026-11-p0-privacy | `d763238dd09819ba54dab5c3bb1e076a4c3730e1` |
| https://github.com/IAmPaddySham/Afterstring | update-2026-11-p1-articles | `c10974ef37d6eb69f53cb1d911813a2c39e4de25` |
| https://github.com/IAmPaddySham/Afterstring | update-2026-11-p2-indexes | `a7fa7a01fd3b0845e8f7ab4fbbccb1996c21d6f9` |
| https://github.com/IAmPaddySham/Afterstring | update-2026-11-p3-licenses | `31768f4b3873787c008c650178792044170a8f2a` |
| https://github.com/IAmPaddySham/Afterstring | update-2026-11-p4-equation | `4e1ce94cc54ac875a0f069ebd90fba36264b1a9b` |
| https://github.com/IAmPaddySham/Afterstring | update-2026-11-p5-afterstring-sync | `dcca9e31bc0e07fb2caac7cd63fe59fb9bc45244` |
| https://github.com/IAmPaddySham/IAmPaddySham | main | `9a59dabb4ee59dd31250ad768600d981ec5f37ab` |
| https://github.com/IAmPaddySham/afterstring-local-model-eval | main | `95611f28ccc32e4462824df4d1c791eb55e642a9` |
| https://github.com/IAmPaddySham/afterstring-model-collapse-toy | main | `ebaa9fde620cd911124ad07a77eab2d66f6a37fd` |
| https://github.com/IAmPaddySham/afterstring-reachability-governor-c1 | main | `66223d5fc33ed4ba6e9e94d8e162b4e66bd54ac6` |
| https://github.com/IAmPaddySham/afterstring-reachability-governor-c2 | main | `0a0bfbc666a4e0d6f4c6a4a38563a298d0210965` |
| https://github.com/IAmPaddySham/afterstring-reachability-governor-c3 | main | `87c2b120d9ec8354aafe55068e290800ed6dd5fb` |

- Public site: https://onebyzero.io (sitemap: https://www.onebyzero.io/sitemap.xml)
- Public X account: https://x.com/i_am_Paddy_Sham

`data/scope.csv` gives file and page counts and coverage notes for each surface.
