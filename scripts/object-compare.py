#!/usr/bin/env python3
"""Check that two object-check.sh dumps have exactly the same values for one object.

Usage: object-compare.py SECTION BASELINE/dump.json OTHER/dump.json

For static context objects every unit must match exactly. Exits 1 on any difference.
"""
import json
import sys

sec, pa, pb = sys.argv[1:4]
top, sub = sec.split(".")


def load(p):
    return {u["context"]["ID"]: (u.get(top) or {}).get(sub) for u in json.load(open(p))}


a, b = load(pa), load(pb)
problems = []
if set(a) != set(b):
    problems.append(f"unit sets differ: {len(set(a) ^ set(b))} units only in one dump")
for name in sorted(set(a) & set(b)):
    if a[name] != b[name]:
        x, y = a[name] or {}, b[name] or {}
        keys = sorted(k for k in set(x) | set(y) if x.get(k) != y.get(k))
        problems.append(f"{name}: differs in {keys}")
print(f"{sec}: {len(set(a) & set(b))} units compared; {len(problems)} differ")
for p in problems[:20]:
    print("  " + p)
sys.exit(1 if problems else 0)
