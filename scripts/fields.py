#!/usr/bin/env python3
"""Every field and its cost in µs per unit.

Usage: fields.py path/to/bench.json > data/fields.md
Rows are sorted by cost. Fields with a page in details/ are linked.
If proposals.json is next to bench.json, tables with a field that a proposed
patch makes cheaper get a "with proposals" column, and the top-level table is
followed by the total decrease.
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


def projected(name, value):
    """The field's cost in this run scaled by the after/baseline ratio measured for its proposals, or None."""
    p = proposals.get(name)
    if not p or p.get("note"):
        return None
    return value * p["after"] / p["baseline"]


def decrease(name, value):
    """'23.1 (−91 %, ndr-1–3)' for a field that proposals make cheaper."""
    p = proposals.get(name)
    if not p:
        return ""
    if p.get("note"):
        return p["note"]
    after = projected(name, value)
    pct = 100 * (value - after) / value
    if pct < 5:
        return f"{value:.1f} (no change, {p['patches']})"
    return f"{after:.1f} (−{pct:.0f} %, {p['patches']})"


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
        P("| field | µs/unit | with proposals: µs/unit (decrease) |")
        P("|---|---:|---|")
    else:
        P("| field | µs/unit |")
        P("|---|---:|")
    for f, v in sorted(rows, key=lambda x: -x[1]):
        link = details(f) if linkify else None
        cell = f"[`{f}`]({link})" if link else f"`{f}`"
        extra = f" {decrease(prefix + f, v)} |" if with_proposals else ""
        P(f"| {cell} | {v:.1f} |{extra}")
    total = sum(v for _, v in rows)
    if not with_proposals:
        P(f"| **sum** | **{total:.1f}** |")
        return
    if prefix:
        # Inner rows don't add up to the object (see above), so show the whole object instead.
        sec = prefix.rstrip(".")
        v = dict(d["top"])[sec]
        P(f"| **sum** | **{total:.1f}** | whole `{sec}`: {decrease(sec, v) or 'no proposal'} |")
        return
    after = sum(projected(prefix + f, v) or v for f, v in rows)
    P(f"| **sum** | **{total:.1f}** | **{after:.1f} (−{100 * (total - after) / total:.0f} %)** |")


if proposals:
    P(
        "The **with proposals** column shows what a field would cost in this run with the prototype "
        "patches in [patches/proposals/](../patches/proposals): its µs/unit here, scaled by the "
        "after/baseline ratio measured for those patches in one session (see "
        "[proposals.json](proposals.json) and the [README](../README.md#proposed-improvements)). "
        "The decrease in parentheses is relative to the field itself.\n"
    )
P("## Top-level fields\n")
P(
    '`fields: ["context.ID", <field>]` vs `fields: ["context.ID"]`. '
    "Linked fields have a page in [details/](../details) that explains what they show "
    "and where the time goes.\n"
)
table(d["top"], linkify=True)
if proposals:
    total = sum(v for _, v in d["top"])
    saved = sum(v - projected(f, v) for f, v in d["top"] if projected(f, v) is not None)
    full = d["full_list_ms"]
    full_after = full - saved * d["units"] / 1000
    P("\n### How much does the total decrease after all the proposals?\n")
    P("| | now | with all proposals | decrease |")
    P("|---|---:|---:|---:|")
    for f, v in sorted(d["top"], key=lambda x: -x[1]):
        a = projected(f, v)
        if a is not None:
            P(f"| `{f}` | {v:.1f} µs/unit | {a:.1f} µs/unit | {v - a:.1f} µs/unit, {100 * (v - a) / total:.0f} % of the sum |")
    P(f"| **sum of the top-level fields** | **{total:.1f} µs/unit** | **{total - saved:.1f} µs/unit** | **−{100 * saved / total:.0f} %** |")
    P(f"| **full List() of {d['units']} units** | **{full:.0f} ms** | **≈ {full_after:.0f} ms** | **−{100 * (full - full_after) / full:.0f} %** |")
    P("")
    P("The full List() estimate subtracts the per-unit savings times the number of units from the "
      "measured full List(). The proposals for different fields apply independently of each other.")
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
