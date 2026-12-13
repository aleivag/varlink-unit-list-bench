# io.systemd.Unit.List() field cost benchmark

How much each field of the systemd `io.systemd.Unit.List()` Varlink reply costs,
per listed unit. It uses the `fields` parameter proposed in
[systemd PR #45017](https://github.com/systemd/systemd/pull/45017) to request
one field at a time.

- [Methodology](#methodology)
- [Reproducing](#reproducing)
- [Results](#results) ([every field: data/fields.md](data/fields.md))
  - [Top-level fields](#top-level-fields)
  - [runtime.CGroup](#runtimecgroup)
  - [context.Exec](#contextexec)
  - [runtime.NeedDaemonReload](#runtimeneeddaemonreload)
  - [runtime.Service and context.Service](#runtimeservice-and-contextservice)
  - [Takeaways](#takeaways)
- [Field details](#field-details)
- [Caveats](#caveats)
- [Files](#files)

## Methodology

- **The tree under test.** The pinned #45017 commit is built (`-O2 -g`) with a
  measurement-only patch, `patches/0001-bench-inner-field-filter.patch`. The
  patch lets the benchmark cut the big nested objects (`context.Exec`,
  `runtime.CGroup`, ...) down to a single inner field.
- **The test manager.** The new `systemd` runs as a throwaway user manager,
  as a transient service of your own user manager. There's no VM, container
  or root.
  - It has the normal user unit search path, the same 17 directories as
    any user manager.
  - It runs in its own mount and user namespace (`PrivateUsers=`,
    `TemporaryFileSystem=`, `BindReadOnlyPaths=`). There, the host's user
    unit and generator directories are empty, except
    `/usr/lib/systemd/user`, which holds a few core targets and slices from
    the tree under test. None of your units are loaded.
  - It also sees the host's mount, device and swap units.
  - It's filled with `sleep infinity` services until it lists exactly 1000
    units.
  - Its session bus address points into its own runtime directory, so it
    never touches your session bus.
- **Top-level fields.** For each field X, `fields: ["context.ID", X]` and
  `fields: ["context.ID"]` are requested back to back, 31 times, alternating
  which goes first. X's cost is the median of the differences, divided by
  the number of units.
- **Inner fields.** `fields` only selects top-level fields, so the
  measurement patch adds a filter for the fields *inside* the nested objects
  (`context.Exec`, `runtime.CGroup`, ...). Each inner field X is measured the
  same way: the object reduced to just X against the object reduced to `{}`.
- **Units.** Everything is in **µs per listed unit**: 1 µs/unit is 1 ms on a
  `List()` of 1000 units.
- **Presence.** One full `List()` also counts how many units carry each
  field, since a field costs nothing on units where it is omitted.

## Reproducing

Needs a host with a running systemd user manager, systemd's build
dependencies, `meson`, `ninja`, `jq`, `python3`, and access to GitHub.

```sh
./run.sh                                # ~15 min; report in results/<timestamp>/report.md
UNITS=2000 ROUNDS=11 ./run.sh           # any value in config.sh can be overridden
```

`run.sh` calls the steps in `scripts/` in order: fetch, build, start manager,
bench, report, and stop manager on exit.

## Results

Note: the full field-by-field details are in [`data/fields.md`](data/fields.md).
A full `List()` of the 1000 units takes 1116 ms. Asking for `context.ID`
alone takes 5 ms. The sections below go through the expensive fields.

A sample run from 2026-12-15 is in [`data/`](data): the full per-field tables with
how many units carry each field ([`report.md`](data/report.md)), the raw
numbers (`bench.json`) and the environment (`meta.json`). It used an AMD EPYC
Genoa VM with 96 vCPUs and kernel 6.16.

### Top-level fields

| field | µs/unit | units with it |
|---|---:|---:|
| [`runtime.NeedDaemonReload`](details/runtime.NeedDaemonReload.md) | 363.3 | 1000 |
| [`runtime.CGroup`](details/runtime.CGroup.md) | 260.3 | 795 |
| [`context.Exec`](details/context.Exec.md) | 184.8 | 886 |
| [`context.CGroup`](details/context.CGroup.md) | 31.8 | 889 |
| [`context.Service`](details/context.Service.md) | 20.9 | 793 |
| [`runtime.Service`](details/runtime.Service.md) | 18.4 | 793 |
| [`context.Kill`](details/context.Kill.md) | 4.9 | 887 |
| [the other 106 fields](data/fields.md#top-level-fields) | 0–3.7 each, 118.2 together | |

Six fields make up about 88 % of the cost: `NeedDaemonReload`, `runtime.CGroup`,
`context.Exec`, `context.CGroup` and the two Service structs. Everything
else is a few µs at most: names, states, timestamps and dependency lists.

### runtime.CGroup

[Details](details/runtime.CGroup.md).

Total 260 µs/unit. Almost all of it is 15 fields that each read a cgroupfs
file per unit, at 9–46 µs each:

- `MemoryAvailable` costs 46.0 µs. It also takes the memory limits of every
  slice above the unit into account.
- `EffectiveTasksMax` costs 21.9 µs.
- `CPUUsageNSec` and the four `IO*` counters cost 18–20 µs each.
- `MemoryCurrent`, `MemoryPeak`, the swap and zswap counters, `TasksCurrent`
  and `EffectiveMemoryMax/High` cost about 9–15 µs each.

The fields that come from memory are cheap: `ID` costs 0.7 µs and `Path`
1.2 µs. Asking for the cgroup of a unit is cheap; asking for its resource
usage is not.

### context.Exec

[Details](details/context.Exec.md).

Total 185 µs/unit. Unlike `runtime.CGroup`, the cost is spread out:

- `Limits` (the 16 `rlimit`s) costs 20.5 µs and `CapabilityBoundingSet`
  12.8 µs.
- The three image policies cost about 5 µs each.
- 57 more of the 140 fields are emitted for nearly every unit. Most are enums
  and booleans such as `ProtectSystem` or `PrivateTmp`, and they cost
  1.6–3.5 µs each, 118 µs together.

There is no single field to drop here. The cost is simply that `ExecContext`
is large and most of it is always emitted.

### runtime.NeedDaemonReload

[Details](details/runtime.NeedDaemonReload.md).

363.3 µs/unit, for a boolean that was `false` on every unit.

For each unit, the manager looks for drop-in directories under every
directory of the unit search path, bypassing its cache, and stats the unit
file and its drop-ins. That's about 820 syscalls per unit with the 17
directories of a user manager; most probe directories that don't exist. This
field alone is about a third of a full `List()`, more than any other field.

### runtime.Service and context.Service

[Details](details/runtime.Service.md), [details](details/context.Service.md).

These are cheap: 18.4 and 20.9 µs/unit.

- The biggest fields are `ExecStartStatus` (3.4), `ExecMain` (3.4) and
  `ExecStart` (4.5), the objects with the command line, PIDs, exit status and
  timestamps.
- The other `Exec*Status` fields cost nothing here only because the test
  services have no `ExecStartPre=`, `ExecStop=`, etc. A field is omitted when
  unset, so its cost depends on the units that are loaded.

### Takeaways

- A client that needs only names and states pays about 5–10 µs per unit. The
  full reply costs about 1100 µs per unit.
- Leaving out `runtime.NeedDaemonReload`, `runtime.CGroup` and
  `context.Exec` saves about 72 % of a full `List()`.
- Inside `runtime.CGroup`, the expensive part is the resource counters (the
  cgroupfs reads). The cgroup ID and path are almost free, so being able to
  ask for just those would pay off.
- Inside `context.Exec`, the cost is spread over many small fields. Filtering
  individual fields there gains little compared to skipping the whole
  object.

## Field details

One page per nested object and expensive field. Each says what the field
shows, where the time goes (in-memory JSON, cgroupfs reads, filesystem probes,
syscalls), and the syscall counts from `strace -c` on the test manager:

| page | µs/unit | where the time goes |
|---|---:|---|
| [runtime.NeedDaemonReload](details/runtime.NeedDaemonReload.md) | 363 | probes every drop-in directory candidate on the unit search path |
| [runtime.CGroup](details/runtime.CGroup.md) | 260 | reads 24 cgroupfs and `/proc` files per unit |
| [context.Exec](details/context.Exec.md) | 185 | 140 fields; `Limits` calls `getrlimit()` 14×; fallbacks query the manager's own settings |
| [context.CGroup](details/context.CGroup.md) | 32 | about 20 always-emitted settings, pure JSON |
| [context.Service](details/context.Service.md) | 21 | command lines plus 16 always-emitted settings |
| [runtime.Service](details/runtime.Service.md) | 18 | exec status objects; `MainPID` costs a `name_to_handle_at()` |
| [context.Kill](details/context.Kill.md) | 5 | 7 scalars |

## Caveats

- **Not fully isolated from the host.**
  - The mount, device and swap units (about 190 here) come from the host and
    count towards the 1000. Mount and swap units have their own
    `context.Exec` and `context.CGroup`.
  - The host's kernel and CPUs are shared, so other load adds noise.
  - Values within a few tenths of a µs of zero are noise.
- **This is a user manager, not PID 1.** The system manager lists a different
  mix of units, and its services usually have much bigger `ExecContext`s. The
  per-field costs carry over; the totals depend on the units.
- **Syscall fields depend on the machine.** `runtime.CGroup` and
  `runtime.NeedDaemonReload` depend on the kernel and filesystem more than
  on the build.
- **The patch is a measurement hack.** It is not what #45017 proposes; the PR
  filters only top-level fields.
- **The inner-field filter only filters the output.**
  - Values that the C code computes as plain arguments to `sd_json_buildo()`
    are computed whether or not they are emitted, so their cost lands in the
    section's "empty object" baseline instead of on a field.
  - That's why the inner fields of `context.Exec` add up to 168 µs/unit
    against 185 for the whole object.
  - Callbacks only run when their field is emitted, so their cost is
    attributed correctly.
- **The pinned commit may move.** `SYSTEMD_REF` in `config.sh` points at the
  #45017 branch of `aleivag/systemd`. If that branch is rewritten, point it
  at a commit that still exists.

## Files

| path | what |
|---|---|
| `config.sh` | all settings (commit, build type, `UNITS`, `ROUNDS`, paths) |
| `run.sh` | runs every step and writes `results/<timestamp>/` |
| `scripts/fetch.sh` | fetches the pinned commit into `work/systemd` and applies the patch |
| `scripts/build.sh` | builds `systemd` and `varlinkctl` in `work/build` |
| `scripts/start-manager.sh` | starts the test manager in its namespace, with runtime directory `/tmp/ulbench-$UID`, and adds the services |
| `scripts/bench.py` | the measurement, writes `bench.json` |
| `scripts/report.py` | `bench.json` + `meta.json` → `report.md` |
| `scripts/fields.py` | `bench.json` → a table of every field (`data/fields.md`), linking `details/` |
| `details/` | one page per nested object and expensive field: what it shows and where the time goes |
| `scripts/stop-manager.sh` | stops the test manager and removes its runtime directory |
| `patches/` | the measurement-only patch |
| `data/` | the published run; `data/fields.md` has every field |
