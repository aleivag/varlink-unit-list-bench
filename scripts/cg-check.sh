#!/bin/bash
# Measure runtime.CGroup and each of its inner fields on the current build of
# work/systemd, count its syscalls, dump its values, and check that per-call
# snapshots are not stale. Used to evaluate patches/proposals/cg-*.patch.
#
#   scripts/cg-check.sh LABEL OUTDIR     # writes OUTDIR/LABEL/
#   scripts/cg-compare.py OUTDIR/A/dump.json OUTDIR/B/dump.json
#
# Run from the repo root after ./run.sh (or fetch.sh + build.sh). Starts and stops
# its own test manager. Needs sudo for strace and sysctl.
set -euo pipefail
. ./config.sh
LABEL=$1; OUT=$2/$LABEL; mkdir -p "$OUT"
trap './scripts/stop-manager.sh' EXIT
./scripts/start-manager.sh >/dev/null
PID=$(systemctl --user show -P MainPID "$MGR_UNIT")
VL() { "$BUILD/varlinkctl" call --collect "$SOCKET" io.systemd.Unit.List "$1"; }

# 1. Timing, same method as bench.py.
python3 -I - "$SOCKET" "$INNER_FILTER_FILE" "$ROOT/scripts" "$SRC/src/shared/varlink-io.systemd.Unit.c" \
        > "$OUT/timing.json" <<'PY'
import json, statistics, sys
sys.path.insert(0, sys.argv[3])
from bench import Client, idl_fields
c = Client(sys.argv[1], sys.argv[2])
src = open(sys.argv[4]).read()
_, n, _ = c.list(["context.ID"])
def paired(base, test, rounds=31):
    d = []
    for r in range(rounds):
        if r % 2: t = test()[0]; b = base()[0]
        else: b = base()[0]; t = test()[0]
        d.append(t - b)
    return statistics.median(d) / n
out = {"units": n}
out["top"] = paired(lambda: c.list(["context.ID"]), lambda: c.list(["context.ID", "runtime.CGroup"]))
out["inner"] = {}
for f in idl_fields(src, "CGroupRuntime"):
    out["inner"][f] = paired(lambda: c.list(["context.ID", "runtime.CGroup"], ["__none__"]),
                             lambda: c.list(["context.ID", "runtime.CGroup"], [f]))
c.set_inner(None)
out["full_list_ms"] = statistics.median(c.list()[0] for _ in range(11)) / 1e3
print(json.dumps(out, indent=1))
PY
python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1])); print("runtime.CGroup %.1f µs/unit, inner sum %.1f, full List %.1f ms" % (d["top"], sum(d["inner"].values()), d["full_list_ms"]))' "$OUT/timing.json"

# 2. Syscalls for one List() with runtime.CGroup, minus one without it, per unit that has it.
for t in base cg; do
        f='{"fields":["context.ID"]}'; [[ $t == cg ]] && f='{"fields":["context.ID","runtime.CGroup"]}'
        sudo strace -f -c -o "$OUT/strace-$t.txt" -p "$PID" & sp=$!
        sleep 0.7; VL "$f" >/dev/null; sleep 0.5
        sudo kill -INT "$sp"; wait "$sp" 2>/dev/null || true
done
VL '{"fields":["context.ID","runtime.CGroup"]}' > "$OUT/dump.json"
python3 -I - "$OUT" <<'PY' | tee "$OUT/syscalls.txt"
import json, os, sys
def parse(fn):
    d = {}
    for l in open(fn):
        p = l.split()
        if len(p) >= 5 and p[0][0].isdigit() and p[-1] != "total":
            d[p[-1]] = (int(p[3]), int(p[4]) if len(p) == 6 else 0)
    return d
o = sys.argv[1]
a = parse(os.path.join(o, "strace-base.txt")); b = parse(os.path.join(o, "strace-cg.txt"))
n = sum(1 for u in json.load(open(os.path.join(o, "dump.json"))) if (u.get("runtime") or {}).get("CGroup"))
diff = {k: (b.get(k, (0, 0))[0] - a.get(k, (0, 0))[0]) / n for k in set(a) | set(b)}
fail = (b.get("openat", (0, 0))[1] - a.get("openat", (0, 0))[1]) / n
diff = {k: round(v, 1) for k, v in diff.items() if abs(v) >= 0.1}
print(f"units with runtime.CGroup: {n}; syscalls per unit: {round(sum(diff.values()), 1)}; "
      f"files opened per unit: {round(diff.get('openat', 0) - fail, 1)} (+{round(fail, 1)} failed); "
      f"{dict(sorted(diff.items(), key=lambda x: -x[1]))}")
PY

# 3. Freshness: a sysctl change must show up in the next call (per-call snapshots only).
q() { VL '{"name":"ulbench-7.service","fields":["runtime.CGroup"]}' | jq -r '.[0].runtime.CGroup.EffectiveTasksMax'; }
orig=$(sysctl -n kernel.threads-max)
before=$(q); sudo sysctl -q -w kernel.threads-max=20000; after=$(q); sudo sysctl -q -w kernel.threads-max="$orig"; restored=$(q)
echo "EffectiveTasksMax: $before, with threads-max=20000: $after, restored: $restored" | tee "$OUT/freshness.txt"
