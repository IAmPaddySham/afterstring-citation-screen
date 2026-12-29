#!/usr/bin/env python3
"""Wrapper (29 Dec 2026) around the unmodified screen/screen.py.

It imports the unmodified screen.py and points its module-level
LOCK and CITATIONS paths at the files named here. All matching logic, controls
and the snapshot check are the original code. The original code still prints
the labels "AUDIT-SNAPSHOTS/sources.lock" and "data/citations.csv"; the header
lines printed by this wrapper name the files actually used.

Usage: python3 -B screen/screen_wrapper_2026-12-29.py --lock L --citations C --blacklight F --metascience F --retraction-watch F
"""
import argparse, hashlib, importlib.util, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(HERE, "screen", "screen.py")
ap = argparse.ArgumentParser()
ap.add_argument("--lock", required=True)
ap.add_argument("--citations", required=True)
a, rest = ap.parse_known_args()
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
rel = lambda p: os.path.relpath(os.path.abspath(p), HERE)
print("# wrapper 2026-12-29: unmodified screen.py sha256=" + sha(SRC))
print("# lock actually used: " + rel(a.lock) + " sha256=" + sha(a.lock))
print("# citations actually used: " + rel(a.citations) + " sha256=" + sha(a.citations))
spec = importlib.util.spec_from_file_location("screen_orig", SRC)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.LOCK = os.path.abspath(a.lock)
m.CITATIONS = os.path.abspath(a.citations)
sys.argv = [SRC] + rest
sys.exit(m.main())
