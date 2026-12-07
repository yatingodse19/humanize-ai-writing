#!/usr/bin/env python3
"""Check that the scanner still catches the core patterns in the sample texts.

Run from the repo root:  python3 tests/test_scanner.py
"""
import importlib.util
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location(
    "scan_tells", os.path.join(ROOT, "skills", "humanize-ai-writing", "scripts", "scan_tells.py"))
scan = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scan)

# sample file -> pattern ids the scanner must find in it
EXPECTED = {
    "bio.md": {"trailing-ing", "significance-puffery", "media-coverage", "weasel-attribution", "online-presence"},
    "linkedin.md": {"isnt-its", "bold-label-colon", "emoji-bullet", "hashtag-wall", "linkedin"},
    "product-blog.md": {"not-just-but", "rather-than", "importance-flag", "tradeoff-free", "closing-offer"},
    "readme.md": {"heading-echo", "objection-preempt", "fake-alternative", "previous-version", "fake-candid"},
}

CLEAN = ("Rao was born in Victoria in 1979. She earned her PhD at the University of British Columbia "
         "in 2008, and in 2014 she founded the Salish Sea Kelp Project, which has replanted more than "
         "40 hectares of bull kelp. The CBC has reported on her work.")


def main():
    failures = 0
    for name, want in EXPECTED.items():
        text = open(os.path.join(ROOT, "tests", "samples", name), encoding="utf-8").read()
        res = scan.scan(text)
        found = {h["id"] for h in res["hits"]}
        missing = want - found
        heavy = res["score_per_100_words"] > 3
        status = "ok" if not missing and heavy else "FAIL"
        failures += status == "FAIL"
        print(f"{status:4} {name:16} score={res['score_per_100_words']:>6}  missing={sorted(missing) or '-'}")
    clean = scan.scan(CLEAN)
    ok = clean["score_per_100_words"] < 1
    failures += not ok
    print(f"{'ok' if ok else 'FAIL':4} {'plain prose':16} score={clean['score_per_100_words']:>6}  (should stay under 1)")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
