#!/usr/bin/env python3
"""Turn bench.json (+ meta.json next to it) into a markdown report."""

import json
import os
import sys

d = json.load(open(sys.argv[1]))
meta_path = os.path.join(os.path.dirname(sys.argv[1]), "meta.json")
meta = json.load(open(meta_path)) if os.path.exists(meta_path) else {}
pres = d.get("presence", {})
n = d["units"]

O = []
P = O.append
P("# io.systemd.Unit.List: cost per field, per unit\n")
if meta:
    P("| | |")
    P("|---|---|")
    for k, v in meta.items():
        P(f"| {k} | `{v}` |")
    P("")
P(
    f"{n} units, {d['rounds']} rounds. Full List: {d['full_list_ms']:.1f} ms; "
    f'`fields: ["context.ID"]` only: {d["context_id_only_ms"]:.1f} ms.\n'
)
P(
    f"Each value is the median, over {d['rounds']} back-to-back pairs, of (request with the field − the same "
    f"request without it), divided by {n}. 1 µs/unit = {n / 1000:g} ms on the whole List call. "
    "Values within a few tenths of a µs of zero are noise.\n"
)
P(
    f'"units with it" is how many of the {n} units carry the field in a full reply: a field costs '
    "nothing on units where it is omitted, so its cost depends on what is loaded.\n"
)


def table(rows, prefix=""):
    P("| field | µs/unit | units with it |")
    P("|---|---:|---:|")
    for f, v in sorted(rows, key=lambda x: -x[1]):
        P(f"| `{f}` | {v:.1f} | {pres.get(prefix + f, 0)} |")


P("## Top-level fields\n")
P('`fields: ["context.ID", <field>]` vs `fields: ["context.ID"]`.\n')
table(d["top"])
for sec, rows in d["inner"].items():
    P(f"\n## Inside `{sec}`\n")
    P(
        f'`fields: ["context.ID", "{sec}"]` with `{sec}` reduced to <field> vs reduced to an empty object. '
        f"Sum of the rows: {sum(v for _, v in rows):.1f} µs/unit.\n"
    )
    table(rows, sec + ".")
print("\n".join(O))
