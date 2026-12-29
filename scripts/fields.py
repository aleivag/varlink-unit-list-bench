#!/usr/bin/env python3
"""Every field and its cost in µs per unit, at the baseline and on upstream main.

Usage: fields.py data/bench.json data/main/bench.json > data/fields.md

The first file is the baseline run, the second the run on upstream main. Rows
are sorted by their cost on main. Fields with a page in details/ are linked.
If proposals.json is next to the baseline bench.json, tables with a field that
an open proposal makes cheaper get a "still to go" column: the field's cost on
main scaled by what the proposals that are not merged yet measured. The
top-level table is followed by the totals.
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


if len(sys.argv) != 3:
    raise SystemExit(__doc__)
base = json.load(open(sys.argv[1]))
main = json.load(open(sys.argv[2]))
proposals_path = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "proposals.json")
proposals = json.load(open(proposals_path))["fields"] if os.path.exists(proposals_path) else {}


def to_go(name, value):
    """The field's cost on main, scaled by what the open proposals measured, or None.

    A proposal entry has the field's cost before (baseline) and after all its patches (after). When
    some of its patches are merged, merged_value is the cost measured with only those, which is
    where main starts from."""
    p = proposals.get(name)
    if not p or p.get("note"):
        return None
    start = p.get("merged_value", p["baseline"])
    return value * p["after"] / start


def to_go_cell(name, value):
    """'23.1 (−32 %, ndr-2–3)' for a field that open proposals make cheaper."""
    p = proposals.get(name)
    if not p:
        return ""
    if p.get("note"):
        return p["note"]
    after = to_go(name, value)
    pct = 100 * (value - after) / value if value else 0
    patches = p.get("open_patches", p["patches"])
    if pct < 5:
        return f"{value:.1f} (no change, {patches})"
    return f"{after:.1f} (−{pct:.0f} %, {patches})"


def change(b, m):
    """' (−87 %)' from baseline to main, left out when it is likely noise."""
    if b is None:
        return " (new)"
    if abs(m - b) < 1 or abs(m - b) < 0.3 * abs(b):
        return ""
    return f" ({'−' if m < b else '+'}{100 * abs(m - b) / b:.0f} %)"


O = []
P = O.append
P("# io.systemd.Unit.List(): every field, µs per unit\n")
P(
    "Median over {} back-to-back pairs of (request with the field − the same request without it), "
    "divided by the number of units: 1 µs/unit = 1 ms on a List() of 1000 units. "
    "Values within a few tenths of a µs of zero are noise, and fields that read cgroup files vary "
    "by up to about 30 % from run to run, so the change from the baseline is only marked when it is at "
    "least 30 % and 1 µs/unit. "
    "See the [README](../README.md#methodology) for the method.\n".format(main["rounds"])
)
P(
    "**baseline** is the run of 2026-12-18 on the commit the benchmark was first pinned to "
    "([meta.json](meta.json)). **main** is the run on upstream main ([main/meta.json](main/meta.json)), "
    "which has [systemd#45554](https://github.com/systemd/systemd/pull/45554) (ndr-1). Both runs used "
    "the same VM. **still to go** is what the proposals that are not merged yet would leave of a "
    "field on main: its µs/unit on main, scaled by the ratio those patches measured "
    "([proposals.json](proposals.json), [README](../README.md#proposed-improvements)).\n"
)
P("| | units | full List() | `context.ID` only |")
P("|---|---:|---:|---:|")
P(f"| baseline | {base['units']} | {base['full_list_ms']:.1f} ms | {base['context_id_only_ms']:.1f} ms |")
P(f"| main | {main['units']} | {main['full_list_ms']:.1f} ms | {main['context_id_only_ms']:.1f} ms |")
P("")

sections = list(main["inner"])
P("- [Top-level fields](#top-level-fields)")
P("- [How much is left to go?](#how-much-is-left-to-go)")
for sec in sections:
    P(f"- [Inside {sec}](#inside-{sec.replace('.', '').lower()})")
P("")


def table(base_rows, main_rows, linkify=False, prefix=""):
    b = dict(base_rows)
    rows = list(main_rows)
    with_proposals = any(prefix + f in proposals for f, _ in rows)
    head = "| field | baseline µs/unit | main µs/unit |"
    sep = "|---|---:|---:|"
    if with_proposals:
        head += " still to go: µs/unit (decrease from main) |"
        sep += "---|"
    P(head)
    P(sep)
    for f, v in sorted(rows, key=lambda x: -x[1]):
        link = details(f) if linkify else None
        cell = f"[`{f}`]({link})" if link else f"`{f}`"
        bv = b.get(f)
        bcell = f"{bv:.1f}" if bv is not None else "—"
        extra = f" {to_go_cell(prefix + f, v)} |" if with_proposals else ""
        P(f"| {cell} | {bcell} | {v:.1f}{change(bv, v)} |{extra}")
    btotal = sum(b.values())
    mtotal = sum(v for _, v in rows)
    line = f"| **sum** | **{btotal:.1f}** | **{mtotal:.1f}** |"
    if with_proposals:
        if prefix:
            # Inner rows don't add up to the object (see above), so show the whole object instead.
            sec = prefix.rstrip(".")
            v = dict(main["top"])[sec]
            line += f" whole `{sec}`: {to_go_cell(sec, v) or 'no open proposal'} |"
        else:
            after = sum(to_go(f, v) or v for f, v in rows)
            line += f" **{after:.1f} (−{100 * (mtotal - after) / mtotal:.0f} %)** |"
    P(line)


P("## Top-level fields\n")
P(
    '`fields: ["context.ID", <field>]` vs `fields: ["context.ID"]`. '
    "Linked fields have a page in [details/](../details) that explains what they show "
    "and where the time goes.\n"
)
table(base["top"], main["top"], linkify=True)

P("\n## How much is left to go?\n")
btotal = sum(v for _, v in base["top"])
mtotal = sum(v for _, v in main["top"])
saved = sum(v - to_go(f, v) for f, v in main["top"] if to_go(f, v) is not None)
full_after = main["full_list_ms"] - saved * main["units"] / 1000
bt = dict(base["top"])
P("| | baseline | main | still to go | open proposals |")
P("|---|---:|---:|---:|---|")
for f, v in sorted(main["top"], key=lambda x: -x[1]):
    a = to_go(f, v)
    if a is not None:
        p = proposals[f]
        P(f"| `{f}` | {bt[f]:.1f} µs/unit | {v:.1f} µs/unit | {a:.1f} µs/unit | {p.get('open_patches', p['patches'])} |")
P(f"| **sum of the top-level fields** | **{btotal:.1f} µs/unit** | **{mtotal:.1f} µs/unit** | "
  f"**{mtotal - saved:.1f} µs/unit** | |")
P(f"| **full List() of {main['units']} units** | **{base['full_list_ms']:.0f} ms** | "
  f"**{main['full_list_ms']:.0f} ms** | **≈ {full_after:.0f} ms** | |")
P("")
P(
    f"From the baseline to main, the sum of the top-level fields went down by "
    f"{100 * (btotal - mtotal) / btotal:.0f} % and the full List() by "
    f"{100 * (base['full_list_ms'] - main['full_list_ms']) / base['full_list_ms']:.0f} %. "
    f"The open proposals would take the sum on main down by another {100 * saved / mtotal:.0f} %, "
    f"and the full List() by about {100 * (main['full_list_ms'] - full_after) / main['full_list_ms']:.0f} %. "
    "The full List() estimate subtracts the per-unit savings times the number of units from the "
    "measured full List() on main. The proposals for different fields apply independently of each other."
)

for sec in sections:
    P(f"\n## Inside {sec}\n")
    link = details(sec)
    if link:
        P(f"What it shows and why it costs what it costs: [details/{sec}.md]({link}).\n")
    P(
        f"`{sec}` reduced to <field> vs reduced to an empty object. Values that are computed "
        "whether or not they are emitted (plain arguments rather than callbacks) are part of "
        "that baseline, while each row also pays the fixed cost of a non-empty object, so the "
        "rows don't add up exactly to the section's top-level cost.\n"
    )
    table(base["inner"].get(sec, []), main["inner"][sec], prefix=sec + ".")
print("\n".join(O))
