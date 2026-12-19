#!/usr/bin/env python3
"""Every field and its cost in µs per unit.

Usage: fields.py path/to/bench.json > data/fields.md
Rows are sorted by cost. Fields with a page in details/ are linked.
"""

import json
import os
import sys

DETAILS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "details")


def details(name):
    """Link to details/<name>.md, relative to data/, if that page exists."""
    if os.path.exists(os.path.join(DETAILS, name + ".md")):
        return f"../details/{name}.md"
    return None


if len(sys.argv) != 2:
    raise SystemExit(__doc__)
d = json.load(open(sys.argv[1]))

O = []
P = O.append
P("# io.systemd.Unit.List(): every field, µs per unit\n")
P(
    "Median over {} back-to-back pairs of (request with the field − the same request without it), "
    "divided by the number of units: 1 µs/unit = 1 ms on a List() of 1000 units. "
    "Values within a few tenths of a µs of zero are noise. "
    "See the [README](../README.md#methodology) for the method.\n".format(
        d["rounds"]
    )
)
P("| units | full List() | `context.ID` only |")
P("|---:|---:|---:|")
P(f"| {d['units']} | {d['full_list_ms']:.1f} ms | {d['context_id_only_ms']:.1f} ms |")
P("")

sections = list(d["inner"])
P("- [Top-level fields](#top-level-fields)")
for sec in sections:
    P(f"- [Inside {sec}](#inside-{sec.replace('.', '').lower()})")
P("")


def table(rows, linkify=False):
    P("| field | µs/unit |")
    P("|---|---:|")
    for f, v in sorted(rows, key=lambda x: -x[1]):
        link = details(f) if linkify else None
        cell = f"[`{f}`]({link})" if link else f"`{f}`"
        P(f"| {cell} | {v:.1f} |")
    P(f"| **sum** | **{sum(v for _, v in rows):.1f}** |")


P("## Top-level fields\n")
P(
    '`fields: ["context.ID", <field>]` vs `fields: ["context.ID"]`. '
    "Linked fields have a page in [details/](../details) that explains what they show "
    "and where the time goes.\n"
)
table(d["top"], linkify=True)
for sec in sections:
    P(f"\n## Inside {sec}\n")
    link = details(sec)
    if link:
        P(
            f"What it shows and why it costs what it costs: [details/{sec}.md]({link}).\n"
        )
    P(
        f"`{sec}` reduced to <field> vs reduced to an empty object. Values that are computed "
        "whether or not they are emitted (plain arguments rather than callbacks) are part of "
        "that baseline, while each row also pays the fixed cost of a non-empty object, so the "
        "rows don't add up exactly to the section's top-level cost.\n"
    )
    table(d["inner"][sec])
print("\n".join(O))
