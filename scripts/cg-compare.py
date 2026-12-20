#!/usr/bin/env python3
"""Compare the runtime.CGroup values of two cg-check.sh dumps, unit by unit.

Usage: cg-compare.py BASELINE/dump.json OTHER/dump.json

The dumps come from two different test managers, so live values move a little:
- fields that must match exactly: Path, the effective limits, IO counters,
  TasksCurrent, OOM counters, and which fields are present at all;
- live memory and CPU values: compared by median over all units, within 25 %.
The cgroup ID differs between managers and is ignored.
"""
import json
import statistics
import sys

EXACT = {"Path", "EffectiveMemoryMax", "EffectiveMemoryHigh", "EffectiveTasksMax", "TasksCurrent",
         "IOReadBytes", "IOReadOperations", "IOWriteBytes", "IOWriteOperations", "OOMKills", "ManagedOOMKills"}
LIVE = {"MemoryCurrent", "MemoryPeak", "MemorySwapCurrent", "MemorySwapPeak", "MemoryZSwapCurrent",
        "MemoryAvailable", "CPUUsageNSec"}


def load(p):
    return {u["context"]["ID"]: (u.get("runtime") or {}).get("CGroup") or {} for u in json.load(open(p))}


a, b = load(sys.argv[1]), load(sys.argv[2])
common = sorted(set(a) & set(b))
problems = []
if set(a) != set(b):
    problems.append(f"unit sets differ: {len(set(a) ^ set(b))} units only in one dump")
for name in common:
    x, y = a[name], b[name]
    kx, ky = set(x) - {"ID"}, set(y) - {"ID"}
    if kx != ky:
        problems.append(f"{name}: fields differ: {sorted(kx ^ ky)}")
    for f in EXACT & kx & ky:
        if x[f] != y[f]:
            problems.append(f"{name}: {f} {x[f]} != {y[f]}")
for f in sorted(LIVE):
    xs = [a[n][f] for n in common if f in a[n] and f in b[n]]
    ys = [b[n][f] for n in common if f in a[n] and f in b[n]]
    if not xs:
        continue
    mx, my = statistics.median(xs), statistics.median(ys)
    ok = mx == my or (mx and abs(my - mx) / mx <= 0.25)
    print(f"  {f:20} median {mx:>14} vs {my:>14} {'ok' if ok else 'DIFFERS'}")
    if not ok:
        problems.append(f"{f}: medians {mx} vs {my}")
print(f"{len(common)} units compared; {len(problems)} problems")
for p in problems[:20]:
    print("  " + p)
sys.exit(1 if problems else 0)
