#!/usr/bin/env python3
"""Offline citation screen for the Afterstring public corpus.

Python 3 standard library only. No network access.

Usage:
  python3 screen/screen.py --blacklight FILE --metascience FILE --retraction-watch FILE

Steps:
  1. Check the SHA-256 and byte count of each supplied audit CSV against AUDIT-SNAPSHOTS/sources.lock.
  2. Run the positive control: 10.1038/s41586-026-10464-0 must be found in both RNG lists.
  3. Run the negative controls: Shannon 1948 and Shumailov et al. 2024 must not be found in either RNG list.
  4. Join data/citations.csv against the Blacklight list, the Metascience Observatory list and
     the Retraction Watch list by normalized DOI, arXiv ID and exact normalized title.

Exit status: 0 only if every snapshot matches the lock, every control passes, and no citation
matches an RNG list or a Retraction Watch retraction or expression of concern. Otherwise 1.
Row numbers are parsed CSV rows with the header counted as row 1.
"""
import argparse
import csv
import hashlib
import os
import re
import sys
import urllib.parse

csv.field_size_limit(sys.maxsize)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOCK = os.path.join(ROOT, "AUDIT-SNAPSHOTS", "sources.lock")
CITATIONS = os.path.join(ROOT, "data", "citations.csv")

POSITIVE_CONTROL = "10.1038/s41586-026-10464-0"
NEGATIVE_CONTROLS = {
    "Shannon 1948": "10.1002/j.1538-7305.1948.tb01338.x",
    "Shumailov et al. 2024": "10.1038/s41586-024-07566-y",
}
ADVERSE_NATURES = {"retraction", "expression of concern"}


def norm_doi(value):
    s = urllib.parse.unquote(value or "").strip().lower()
    s = re.sub(r"^https?://(dx\.)?doi\.org/", "", s)
    s = re.sub(r"^doi:\s*", "", s)
    return s.rstrip(".").rstrip("/")


def norm_title(value):
    s = (value or "").lower()
    s = re.sub(r"[^\w\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_lock(path):
    lock = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            name, url, size, rows, sha = line.split("\t")
            lock[name] = {"url": url, "bytes": int(size), "rows": int(rows), "sha256": sha}
    return lock


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def dois_in(text):
    text = urllib.parse.unquote(text or "")
    return {norm_doi(m) for m in re.findall(r"10\.\d{4,9}/[^\s\"<>']+", text)}


def build_blacklight(rows):
    dois, titles, ids = {}, {}, {}
    for i, r in enumerate(rows):
        rowno = i + 2
        for d in dois_in(r.get("paper_link", "")):
            dois.setdefault(d, []).append(rowno)
        t = norm_title(r.get("title", ""))
        if t:
            titles.setdefault(t, []).append(rowno)
        blob = " ".join(r.values())
        for a in re.findall(r"arxiv[.:/ ]+(?:abs/)?(\d{4}\.\d{4,5})", blob, re.I):
            ids.setdefault(a, []).append(rowno)
    return {"dois": dois, "titles": titles, "arxiv": ids, "rows": len(rows)}


def build_metascience(rows):
    dois, titles, ids = {}, {}, {}
    for i, r in enumerate(rows):
        rowno = i + 2
        d = norm_doi(r.get("doi", ""))
        if d:
            dois.setdefault(d, []).append(rowno)
        t = norm_title(r.get("title", ""))
        if t:
            titles.setdefault(t, []).append(rowno)
        for a in re.findall(r"arxiv[.:/ ]+(?:abs/)?(\d{4}\.\d{4,5})", " ".join(r.values()), re.I):
            ids.setdefault(a, []).append(rowno)
    return {"dois": dois, "titles": titles, "arxiv": ids, "rows": len(rows)}


def build_retraction_watch(rows):
    dois, titles = {}, {}
    for i, r in enumerate(rows):
        rowno = i + 2
        nature = (r.get("RetractionNature") or "").strip()
        for col in ("OriginalPaperDOI", "RetractionDOI"):
            d = norm_doi(r.get(col, ""))
            if d and d != "unavailable":
                dois.setdefault(d, []).append((rowno, nature))
        t = norm_title(r.get("Title", ""))
        if t:
            titles.setdefault(t, []).append((rowno, nature))
    return {"dois": dois, "titles": titles, "rows": len(rows)}


def lookup_rng(index, doi, arxiv, title):
    hits = []
    if doi:
        hits += [("doi", n) for n in index["dois"].get(norm_doi(doi), [])]
    if arxiv:
        hits += [("arxiv", n) for n in index["arxiv"].get(arxiv, [])]
        hits += [("arxiv-doi", n) for n in index["dois"].get("10.48550/arxiv." + arxiv.lower(), [])]
    if title:
        hits += [("title", n) for n in index["titles"].get(norm_title(title), [])]
    return hits


def lookup_rw(index, doi, title):
    hits = []
    if doi:
        hits += [(n, nat) for n, nat in index["dois"].get(norm_doi(doi), [])]
    if title:
        hits += [(n, nat) for n, nat in index["titles"].get(norm_title(title), [])]
    return hits


def main():
    ap = argparse.ArgumentParser(description="Offline citation screen (standard library only).")
    ap.add_argument("--blacklight", required=True, help="downloaded seeded_in_paper.csv")
    ap.add_argument("--metascience", required=True, help="downloaded Metascience Observatory CSV")
    ap.add_argument("--retraction-watch", required=True, help="downloaded retraction_watch.csv")
    args = ap.parse_args()

    failures = []
    lock = read_lock(LOCK)
    supplied = {
        "blacklight": args.blacklight,
        "metascience": args.metascience,
        "retraction_watch": args.retraction_watch,
    }
    print("== 1. Snapshot check against AUDIT-SNAPSHOTS/sources.lock")
    for name, path in supplied.items():
        if not os.path.isfile(path):
            print(f"  {name}: FAIL file not found: {path}")
            failures.append(f"{name} file not found")
            continue
        size = os.path.getsize(path)
        sha = sha256_of(path)
        ok = sha == lock[name]["sha256"] and size == lock[name]["bytes"]
        print(f"  {name}: {'OK' if ok else 'FAIL'} bytes={size} sha256={sha}")
        if not ok:
            failures.append(f"{name} does not match sources.lock")
    if failures:
        print("RESULT: FAIL (snapshot mismatch; no screening result is reported)")
        return 1

    bl_rows = read_csv(args.blacklight)
    mo_rows = read_csv(args.metascience)
    rw_rows = read_csv(args.retraction_watch)
    for name, rows in (("blacklight", bl_rows), ("metascience", mo_rows), ("retraction_watch", rw_rows)):
        ok = len(rows) == lock[name]["rows"]
        print(f"  {name}: parsed rows={len(rows)} expected={lock[name]['rows']} {'OK' if ok else 'FAIL'}")
        if not ok:
            failures.append(f"{name} row count")

    bl = build_blacklight(bl_rows)
    mo = build_metascience(mo_rows)
    rw = build_retraction_watch(rw_rows)

    print("== 2. Positive control")
    pc_bl = lookup_rng(bl, POSITIVE_CONTROL, "", "")
    pc_mo = lookup_rng(mo, POSITIVE_CONTROL, "", "")
    pc_ok = bool(pc_bl) and bool(pc_mo)
    print(f"  {POSITIVE_CONTROL}: Blacklight rows {[n for _, n in pc_bl]}, "
          f"Metascience Observatory rows {[n for _, n in pc_mo]} -> {'PASS' if pc_ok else 'FAIL'}")
    if not pc_ok:
        failures.append("positive control")

    print("== 3. Negative controls")
    for label, doi in NEGATIVE_CONTROLS.items():
        h_bl = lookup_rng(bl, doi, "", "")
        h_mo = lookup_rng(mo, doi, "", "")
        ok = not h_bl and not h_mo
        print(f"  {label} ({doi}): Blacklight hits {len(h_bl)}, Metascience Observatory hits {len(h_mo)} -> {'PASS' if ok else 'FAIL'}")
        if not ok:
            failures.append(f"negative control {label}")

    print("== 4. Citation join (data/citations.csv)")
    cites = read_csv(CITATIONS)
    n_rng_hits = 0
    n_rw_adverse = 0
    for c in cites:
        kind = c["identifier_type"]
        ident = c["identifier"].strip()
        doi = ident if kind == "doi" else c.get("journal_doi", "").strip()
        arxiv = ident if kind == "arxiv" else ""
        title = c["title"]
        h_bl = lookup_rng(bl, doi, arxiv, title)
        h_mo = lookup_rng(mo, doi, arxiv, title)
        h_rw = lookup_rw(rw, doi or ("10.48550/arxiv." + arxiv if arxiv else ""), title)
        adverse = [(n, nat) for n, nat in h_rw if nat.lower() in ADVERSE_NATURES]
        if h_bl or h_mo:
            n_rng_hits += 1
        if adverse:
            n_rw_adverse += 1
        flag = "HIT" if (h_bl or h_mo or adverse) else "no hit"
        extra = ""
        if h_rw and not adverse:
            extra = "; Retraction Watch non-adverse rows " + ", ".join(f"{n} ({nat})" for n, nat in h_rw)
        print(f"  {c['citation_id']} {kind}:{ident or '-'} | BL {len(h_bl)} | MO {len(h_mo)} | "
              f"RW adverse {len(adverse)} | {flag}{extra}")
    print(f"  citations screened: {len(cites)}; RNG-list hits: {n_rng_hits}; "
          f"Retraction Watch retractions or expressions of concern: {n_rw_adverse}")
    if n_rng_hits:
        failures.append("RNG-list hit")
    if n_rw_adverse:
        failures.append("Retraction Watch adverse hit")

    if failures:
        print("RESULT: FAIL (" + "; ".join(failures) + ")")
        return 1
    print("RESULT: PASS (snapshots match sources.lock; positive and negative controls pass; "
          "0 RNG-list hits; 0 Retraction Watch retractions or expressions of concern)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
