# `context.Exec`

[← all fields](../data/fields.md#inside-contextexec) · [README](../README.md)

| | |
|---|---:|
| µs/unit | 99.8 |
| units with it | 916 of 1000 |
| fields in the object | 140 |
| syscalls per unit | ~26 |

## What it shows

The `ExecContext`: how the unit's processes are set up.

- user and group, working and root directory, environment
- standard input/output
- resource limits, capabilities, scheduling and IO priorities
- sandboxing (`Protect*`, `Private*`, `Restrict*`, system call filters,
  namespaces)
- credentials, logging, runtime/state/cache/logs directories
- image policies

Services, mounts, swaps and sockets have one. Here those are the 887 services,
25 mounts and 4 swaps.

## Why it costs what it costs

Mostly because the object is big and most of it is always emitted.

- **Many small fields.** 58 of the 140 fields are emitted for nearly every
  unit even when unset, because they report their default (`ProtectSystem:
  "no"`, `PrivateTmp: false`, ...). Each costs 0.8–2.4 µs, 76 µs together.
  Those values are pure in-memory JSON building.
- **`Limits`, 15.5 µs.** It emits all 16 rlimits, soft and hard.
  - For every rlimit that neither the unit nor the manager defaults set, it
    calls `getrlimit()` on the manager itself. That's 14 `prlimit64` calls
    per unit here.
  - It builds the object with `sd_json_variant_merge_objectbo()` once per
    rlimit, copying the growing object 16 times.
- **`CapabilityBoundingSet`, 11.6 µs.** The default bounding set is all
  capabilities, emitted as an array of about 41 strings.
- **`RootImagePolicy`, `MountImagePolicy`, `ExtensionImagePolicy`, about
  3.8 µs each.** Each is formatted as a long policy string
  (`root=verity+signed+…:usr=…`) on every call.
- **`RestrictNamespaces`, `DelegateNamespaces`, about 2 µs each.** Lists of
  namespace names.
- **Fallbacks to the manager's own settings.** Several unset values are
  reported as what the manager itself has. They are read from the kernel for
  every unit:

  | field | when unset, reads |
  |---|---|
  | `CoredumpFilter` | `/proc/self/coredump_filter` (open, read, close) |
  | `Nice` | `getpriority()` |
  | `TimerSlackNSec` | `prctl(PR_GET_TIMERSLACK)` |
  | `CPUSchedulingPolicy`, `CPUSchedulingPriority` | `sched_getscheduler()`, `sched_getparam()` |
  | `IOSchedulingClass`, `IOSchedulingPriority` | `ioprio_get()` |

## Why the inner fields don't add up to the whole (115 vs 100)

The measurement patch filters the *output* of `sd_json_buildo()`, and two
effects pull in opposite directions:

- **Work in the baseline.** The arguments are still evaluated, and most of
  the fallbacks above are plain function arguments
  (`exec_context_get_nice(c)`, ...), so they run on every unit whatever inner
  field is requested. Their cost is part of the "empty object" baseline, not
  of any field. Callbacks (`Limits`, `CapabilityBoundingSet`, ...) only run
  when their field is emitted, so their cost is attributed correctly.
- **A fixed cost in every row.** Each field is measured alone, so each row
  also pays for the object being non-empty, which the whole object pays only
  once. With about 60 emitted fields, that adds up.

Here the second effect wins, and the 140 rows add up to 115 µs/unit, against
100 for the whole object.

## Making it cheaper

Three prototype patches in [`patches/proposals/`](../patches/proposals)
remove the work that is the same for every unit, without changing the
output. They apply on top of the `cg-*` series and each other. Measured in
the same VM session (1000 units, 31 rounds):

| build | µs/unit | syscalls per unit |
|---|---:|---:|
| baseline (with the `cg-*` patches) | 100.0 | 26 |
| + ex-1 | 97.9 | 0 |
| + ex-1, ex-2 | 88.3 | 0 |
| + ex-1 … ex-3 | 79.2 | 0 |

| field | baseline | + ex-1 | + ex-1, ex-2 | + ex-1 … ex-3 |
|---|---:|---:|---:|---:|
| `Limits` | 15.7 | 12.3 | 8.4 | 7.6 |
| `CapabilityBoundingSet` | 8.7 | 8.6 | 9.2 | 4.8 |
| `RootImagePolicy` | 3.9 | 3.8 | 3.7 | 2.1 |
| `MountImagePolicy` | 3.9 | 4.1 | 3.7 | 2.3 |
| `ExtensionImagePolicy` | 3.9 | 3.9 | 3.6 | 2.1 |
| `RestrictNamespaces` | 2.2 | 2.2 | 2.2 | 1.5 |
| `DelegateNamespaces` | 2.0 | 2.0 | 1.8 | 1.3 |

The baseline measured again at the end gave 101.0 µs/unit. The fields that
no patch touches also measured a little lower with the patches (about
0.1 µs each). That's not explained, possibly less allocator churn, and
it's not counted in the table above, only in the object's total.

### ex-1: the manager's own values once per call

[`ex-1-process-values-once-per-call.patch`](../patches/proposals/ex-1-process-values-once-per-call.patch).

The fallbacks above read the manager's own settings for every unit: 14
`getrlimit()`s here, `getpriority()`, `sched_getscheduler()`,
`sched_getparam()`, two `ioprio_get()`s, `PR_GET_TIMERSLACK`, and
`/proc/self/coredump_filter` (and `/proc/self/oom_score_adj` if
`OOMScoreAdjust=` is unset). The patch reads them once per `List()` call,
using cg-1's batch, and every unit that doesn't set its own value reuses
them. The `exec_context_get_*()` functions, which D-Bus also uses, are
unchanged.

That removes all 26 syscalls per unit, but saves only about 2 µs: apart
from the one file read, these syscalls are cheap. Most of the fallbacks
are plain arguments, so their cost was in the "empty object" baseline and
doesn't show on their own rows.

### ex-2: `Limits` in one go

[`ex-2-limits-built-once.patch`](../patches/proposals/ex-2-limits-built-once.patch).

`rlimit_table_with_defaults_build_json()` merged the 16 limits into the
object one at a time with `sd_json_variant_merge_objectbo()`, which copies
the growing object every time. One `sd_json_buildo()` with all 16 pairs
builds it once. With ex-1, `Limits` goes from 15.7 to 8.4 µs/unit.

### ex-3: reuse JSON that repeats across units

[`ex-3-reuse-repeated-json.patch`](../patches/proposals/ex-3-reuse-repeated-json.patch).

Some values are pure functions of a small input, and nearly every unit has
the same input:

- `CapabilityBoundingSet`: all capabilities, an array of about 41 strings;
- the three image policies: the default policy string;
- `RestrictNamespaces`, `DelegateNamespaces`: namespace lists.

The patch keeps the JSON built for the last input of each field, and hands
out a reference when the next unit has the same input. Only the default
image policy is cached, because a unit's own policy could be freed and
another one allocated at the same address. The JSON still has to be
written into each reply, so the cost halves rather than disappearing.

### Checks

`scripts/object-check.sh` dumps `context.Exec` for all 1000 units, and
`scripts/object-compare.py` compares two dumps. For every build, all 1000
units were byte-for-byte the same as the baseline.

### What's left

About 79 µs/unit, nearly all of it the ~60 fields that are emitted for every
unit to report their default, at roughly 1 µs each. Making that cheaper means
emitting less: leaving out default values (opt-in), or letting clients pick
the fields they need inside the object.

## Notes

- **No single field to drop.** `Limits` and `CapabilityBoundingSet` together
  are 27 % of the object. The rest is spread over dozens of fields, so
  skipping the whole object saves far more than filtering inside it.
- **Some work is the same for every unit.** The fallbacks (`getrlimit`,
  `getpriority`, coredump filter, ...) return the manager's own values, which
  are identical for every unit, and are recomputed for each one
  ([ex-1](#ex-1-the-managers-own-values-once-per-call) fixes this).
- **Real services cost more.** These test units are minimal. Hardened system
  services with system call filters, address families, bind paths or
  credentials have longer lists and cost more.
