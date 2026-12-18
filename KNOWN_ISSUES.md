# Known issues and coverage limits

1. **X-only short posts.** Not exhaustively screened. They are not deterministically crawlable in full, and one review pass received no post text from first-party X. 18 X Articles with full text were included from the saved copy (`data/scope.csv`).
2. **onebyzero.io live crawl.** One review pass received HTTP 429 (rate-limited) responses for 590 sitemap URLs. The saved copy used for the inventory holds 309 blog posts plus the blog index, from a sitemap listing 890 blog URLs. Other review passes used saved copies of the site.
3. **Crossref rate limits.** 29 individual Crossref update lookups returned HTTP 429 in one review pass. A later polite re-check (identified User-Agent, 0.5 s between requests) completed the forward and reverse Crossref lookups for the 8 journal DOIs in `data/screening_results.csv` with HTTP 200.
4. **PubPeer.** Not queried paper by paper through an API.
5. **Instagram.** Outside the scope of this first phase.
6. **Zenodo software DOI.** https://doi.org/10.5281/zenodo.10866595 is registered with DataCite rather than Crossref. Its DataCite record lists it as software, "Public code for Model Collapse".
7. **Older commits, images and linked media.** Commits outside the branch tips, text inside images, and media linked from outside the repositories were not scanned. Two binary files on the branch tips (a trajectory PNG and a photograph) were not text-scanned (`data/scope.csv`).
8. **Title-only citations.** 14 works are cited by title without an identifier and are screened by exact normalized title. Surname-only mentions are not caught.
9. **Expression-of-concern coverage.** Crossref notes that the bulk Retraction Watch data's expression-of-concern coverage is less comprehensive (https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/).
10. **Third-party lists.** The audit list files are not redistributed here. Readers download them and check them against `AUDIT-SNAPSHOTS/sources.lock`.
