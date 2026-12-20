#!/usr/bin/env python3
"""Every field and its cost in µs per unit.

Usage: fields.py path/to/bench.json > data/fields.md
Rows are sorted by cost. Fields with a page in details/ are linked.
If proposals.json is next to bench.json, tables with a field that a proposed
patch makes cheaper get a "potential decrease" column.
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
proposals_path = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "proposals.json")
proposals = json.load(open(proposals_path))["fields"] if os.path.exists(proposals_path) else {}


def decrease(name):
    """'−91 % (ndr-1–3)' for a field that proposals make cheaper, from same-session measurements."""
    p = proposals.get(name)
    if not p:
        return ""
    if p.get("note"):
        return p["note"]
    pct = 100 * (p["baseline"] - p["after"]) / p["baseline"]
    if pct < 5:
        return f"none ({p['patches']})"
    return f"−{pct:.0f} % ({p['patches']})"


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


def table(rows, linkify=False, prefix=""):
    with_proposals = any(prefix + f in proposals for f, _ in rows)
    if with_proposals:
        P("| field | µs/unit | potential decrease |")
        P("|---|---:|---|")
    else:
        P("| field | µs/unit |")
        P("|---|---:|")
    for f, v in sorted(rows, key=lambda x: -x[1]):
        link = details(f) if linkify else None
        cell = f"[`{f}`]({link})" if link else f"`{f}`"
        extra = f" {decrease(prefix + f)} |" if with_proposals else ""
        P(f"| {cell} | {v:.1f} |{extra}")
    extra = " |" if with_proposals else ""
    P(f"| **sum** | **{sum(v for _, v in rows):.1f}** |{extra}")


if proposals:
    P(
        "The **potential decrease** column shows how much cheaper a field got with the prototype "
        "patches in [patches/proposals/](../patches/proposals), measured against a baseline in the "
        "same session (see [proposals.json](proposals.json) and the "
        "[README](../README.md#proposed-improvements)).\n"
    )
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
    table(d["inner"][sec], prefix=sec + ".")
print("\n".join(O))
