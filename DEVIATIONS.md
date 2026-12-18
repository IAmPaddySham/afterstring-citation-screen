# Deviations

Differences between individual review passes and the final method, recorded so the result can be read correctly.

1. **Blacklight download on macOS.** One review pass could not download Blacklight's own CSV because of a TLS protocol-version error on macOS. It compared against a third-party republication of the Blacklight list (500 papers, 500 DOIs) instead. The final package pins Blacklight's own CSV, SHA-256 `d48fc53db7a45aca4b6594eccd140f08df842649cae5a968c128450f46f3e931`, which two other review passes and the final check used. That pass advised holding the public package until Blacklight's own CSV was pinned; it is pinned here.
2. **onebyzero.io live crawl and saved copies.** One review pass met HTTP 429 responses for 590 sitemap URLs on the live site. Other passes used saved copies of the site, including a saved copy of 309 blog posts plus the blog index. The inventory therefore rests partly on saved copies rather than a complete live crawl (`KNOWN_ISSUES.md`).
3. **Crossref HTTP 429 responses.** One review pass had 29 individual Crossref update lookups return HTTP 429, leaving the live update status of those works unestablished in that pass. A later polite re-check completed the forward and reverse lookups for the 8 journal DOIs with HTTP 200: only Shumailov et al. (2024) carries an update, the Author Correction of 21 March 2025.
4. **Inventory counts.** Review passes counted 35 or 36 distinct external identifiers, because identifiers were counted in different ways. This package lists 58 rows in `data/citations.csv`: 35 arXiv IDs (33 found by identifier extraction plus 2 works named by title and matched to their arXiv records), 9 DOIs, and 14 works cited by title only.
5. **Screening table name.** The screening table is `data/screening_results.csv`.
