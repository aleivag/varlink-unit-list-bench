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

## Notes

- **No single field to drop.** `Limits` and `CapabilityBoundingSet` together
  are 27 % of the object. The rest is spread over dozens of fields, so
  skipping the whole object saves far more than filtering inside it.
- **Some work is the same for every unit.** The fallbacks (`getrlimit`,
  `getpriority`, coredump filter, ...) return the manager's own values, which
  are identical for every unit, and are recomputed for each one.
- **Real services cost more.** These test units are minimal. Hardened system
  services with system call filters, address families, bind paths or
  credentials have longer lists and cost more.
