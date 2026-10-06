#!/usr/bin/env python3
"""Golden-query check against an ingested gnosis DB. Pass = expected path in top 5.
usage: GNOSIS_MCP_DATABASE_URL=/tmp/test.db python3 tests/golden.py   (ingest ./vault/ into that DB first)"""
import json, os, re, subprocess, sys

here = os.path.dirname(os.path.abspath(__file__))
fails = 0
for line in open(f"{here}/golden.jsonl"):
    g = json.loads(line)
    out = subprocess.run(["gnosis-mcp", "search", g["q"], "-n", "5"], capture_output=True, text=True).stdout
    paths = re.findall(r"^\s+(by-subject/\S+\.md)\s+\(score", out, re.M)
    ok = any(g["expect"] in p for p in paths)
    fails += not ok
    print(("PASS " if ok else "FAIL ") + g["q"], "" if ok else paths)
sys.exit(1 if fails else 0)
