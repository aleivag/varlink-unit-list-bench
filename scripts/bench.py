#!/usr/bin/env python3
"""Measure what each field of io.systemd.Unit.List() costs, per listed unit.

Top-level fields: `fields: ["context.ID", X]` against `fields: ["context.ID"]`.
Inner fields of the structs listed in SECTIONS: the section reduced to X against
the section reduced to an empty object (needs the measurement patch).

Each pair runs back to back, alternating which goes first, and the median of the
differences over all rounds is divided by the number of units.
"""

import argparse
import json
import os
import re
import socket
import statistics
import time

SECTIONS = [
    ("runtime.Service", "ServiceRuntime"),
    ("context.Service", "ServiceContext"),
    ("runtime.CGroup", "CGroupRuntime"),
    ("context.CGroup", "CGroupContext"),
    ("context.Kill", "KillContext"),
    ("context.Exec", "ExecContext"),
]


def idl_fields(src, struct):
    m = re.search(
        r"SD_VARLINK_DEFINE_STRUCT_TYPE\(\s*" + struct + r",(.*?)\);\n", src, re.S
    )
    if not m:
        raise SystemExit(f"struct {struct} not found in the IDL source")
    return re.findall(r"SD_VARLINK_DEFINE_FIELD(?:_BY_TYPE)?\(\s*(\w+)", m.group(1))


class Client:
    def __init__(self, path, inner_filter_file):
        self.sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.sock.connect(path)
        self.inner_filter_file = inner_filter_file

    def set_inner(self, names):
        with open(self.inner_filter_file, "w") as f:
            f.write("\n".join(names or []))

    def list(self, fields=None, inner=None, keep=False):
        """Returns (µs, number of replies, replies if keep)."""
        self.set_inner(inner)
        params = {} if fields is None else {"fields": fields}
        t0 = time.perf_counter_ns()
        self.sock.sendall(
            json.dumps(
                {"method": "io.systemd.Unit.List", "parameters": params, "more": True}
            ).encode()
            + b"\0"
        )
        buf, n, kept = b"", 0, []
        while True:
            chunk = self.sock.recv(1 << 20)
            if not chunk:
                raise SystemExit("connection closed")
            buf += chunk
            *msgs, buf = buf.split(b"\0")
            for m in msgs:
                n += 1
                if keep:
                    kept.append(json.loads(m))
                if b'"continues":true' not in m:
                    if b'"error"' in m:
                        raise SystemExit(m[:300].decode(errors="replace"))
                    return (time.perf_counter_ns() - t0) / 1e3, n, kept


def main():
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("--socket", required=True)
    ap.add_argument(
        "--idl-source",
        required=True,
        help="src/shared/varlink-io.systemd.Unit.c of the tree under test",
    )
    ap.add_argument("--inner-filter-file", required=True)
    ap.add_argument("--rounds", type=int, default=31)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    src = open(a.idl_source).read()
    c = Client(a.socket, a.inner_filter_file)
    try:
        # Presence: how many units carry each field in a full reply.
        _, nunits, replies = c.list(keep=True)
        units = [r.get("parameters", {}) for r in replies]
        presence = {}
        for top in ("context", "runtime"):
            for u in units:
                for k, v in (u.get(top) or {}).items():
                    presence[f"{top}.{k}"] = presence.get(f"{top}.{k}", 0) + 1
        for sec, _ in SECTIONS:
            top, sub = sec.split(".")
            for u in units:
                for k in (u.get(top) or {}).get(sub) or {}:
                    presence[f"{sec}.{k}"] = presence.get(f"{sec}.{k}", 0) + 1

        def paired(base, test):
            d = []
            for r in range(a.rounds):
                if r % 2:
                    t, _, _ = test()
                    b, _, _ = base()
                else:
                    b, _, _ = base()
                    t, _, _ = test()
                d.append(t - b)
            return statistics.median(d) / nunits

        full, _, _ = c.list()
        idonly, _, _ = c.list(["context.ID"])
        out = {
            "units": nunits,
            "rounds": a.rounds,
            "full_list_ms": full / 1e3,
            "context_id_only_ms": idonly / 1e3,
            "top": [],
            "inner": {},
            "presence": presence,
        }

        top_fields = ["context." + f for f in idl_fields(src, "UnitContext")] + [
            "runtime." + f for f in idl_fields(src, "UnitRuntime")
        ]
        for f in top_fields:
            v = paired(
                lambda: c.list(["context.ID"]), lambda: c.list(["context.ID", f])
            )
            out["top"].append([f, v])
            print(f"{f:50} {v:8.2f} µs/unit", flush=True)

        for sec, struct in SECTIONS:
            rows = []
            for n in idl_fields(src, struct):
                v = paired(
                    lambda: c.list(["context.ID", sec], ["__none__"]),
                    lambda: c.list(["context.ID", sec], [n]),
                )
                rows.append([n, v])
                print(f"{sec + '.' + n:50} {v:8.2f} µs/unit", flush=True)
            out["inner"][sec] = rows
    finally:
        c.set_inner(None)

    with open(a.out, "w") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    main()
