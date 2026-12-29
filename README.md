# io.systemd.Unit.List() field cost benchmark

How much each field of the systemd `io.systemd.Unit.List()` Varlink reply costs,
per listed unit. It uses the `fields` parameter proposed in
[systemd PR #45017](https://github.com/systemd/systemd/pull/45017) to request
one field at a time.

**Status:** the first proposal, ndr-1, was merged upstream as
[systemd#45554](https://github.com/systemd/systemd/pull/45554) and ships in
systemd v264. It takes `runtime.NeedDaemonReload` from 260 to 34 µs/unit and
a full `List()` of 1000 units from 607 to 355 ms. [`data/fields.md`](data/fields.md)
compares every field at the baseline and on upstream main, and shows what the
open proposals would still save.

- [Methodology](#methodology)
- [Reproducing](#reproducing)
- [Results](#results) ([every field: data/fields.md](data/fields.md))
  - [Top-level fields](#top-level-fields)
  - [runtime.NeedDaemonReload](#runtimeneeddaemonreload)
  - [context.Exec](#contextexec)
  - [runtime.CGroup](#runtimecgroup)
  - [runtime.Service and context.Service](#runtimeservice-and-contextservice)
  - [Takeaways](#takeaways)
- [Proposed improvements](#proposed-improvements)
  - [Cheaper runtime.NeedDaemonReload](#cheaper-runtimeneeddaemonreload)
  - [Cheaper runtime.CGroup](#cheaper-runtimecgroup)
  - [Cheaper context.Exec](#cheaper-contextexec)
- [Field details](#field-details)
- [Caveats](#caveats)
- [Files](#files)

## Methodology

- **The tree under test.** The pinned #45017 commit is built (`-O2 -g`) with a
  measurement-only patch, `patches/0001-bench-inner-field-filter.patch`. The
  patch lets the benchmark cut the big nested objects (`context.Exec`,
  `runtime.CGroup`, ...) down to a single inner field.
- **The test manager.** The new `systemd` runs as a throwaway user manager,
  as a transient service of your own user manager. It needs no VM,
  container or root.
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

The `IO*` counters of `runtime.CGroup` are only emitted for units with
`IOAccounting=yes`, which is off by default. The published run turns it on for
every unit with a drop-in that the test manager reads:

```sh
sudo mkdir -p /etc/systemd/user.conf.d
printf '[Manager]\nDefaultIOAccounting=yes\n' | sudo tee /etc/systemd/user.conf.d/90-io-accounting.conf
```

A stock distribution VM works fine. The published runs used Fedora 45 in a
[Lima](https://lima-vm.io/) VM on a Mac.

To measure upstream main instead of the pinned commit, point the run at
upstream and at [`patches/main/`](patches/main), which holds #45017 rebased
onto that commit and the measurement patch adapted to it:

```sh
SYSTEMD_GIT=https://github.com/systemd/systemd \
SYSTEMD_REF=a5a28b920e9e90a463558b181ea090a183fe316d \
PATCHES=$PWD/patches/main WORK=$PWD/work-main ./run.sh
```

## Results

Note: the full field-by-field details are in [`data/fields.md`](data/fields.md).
A full `List()` of the 1000 units took 607 ms at the baseline and takes 355 ms
on upstream main. Asking for `context.ID` alone takes 5–6 ms. The sections
below go through the expensive fields.

There are two runs, both in a stock Fedora 45 (kernel 7.2, arm64) in a Lima VM
with 8 vCPUs on an Apple M4 Pro, with `DefaultIOAccounting=yes`:

- **baseline**, 2026-12-18, on the pinned #45017 commit: [`data/`](data).
- **main**, 2026-12-23, on upstream main with #45017 rebased onto it:
  [`data/main/`](data/main). It has ndr-1
  ([systemd#45554](https://github.com/systemd/systemd/pull/45554)).

Each has the full per-field tables with how many units carry each field
(`report.md`), the raw numbers (`bench.json`) and the environment
(`meta.json`).

### Top-level fields

Sorted by the cost on main:

| field | baseline µs/unit | main µs/unit | units with it |
|---|---:|---:|---:|
| [`context.Exec`](details/context.Exec.md) | 99.8 | 99.8 | 916 |
| [`runtime.CGroup`](details/runtime.CGroup.md) | 89.6 | 85.8 | 890 |
| [`runtime.NeedDaemonReload`](details/runtime.NeedDaemonReload.md) | 260.2 | 33.5 (−87 %) | 1000 |
| [`context.CGroup`](details/context.CGroup.md) | 19.8 | 18.0 | 919 |
| [`context.Service`](details/context.Service.md) | 14.2 | 13.6 | 887 |
| [`runtime.Service`](details/runtime.Service.md) | 13.0 | 12.1 | 887 |
| [`context.Kill`](details/context.Kill.md) | 3.3 | 3.2 | 917 |
| [the other 106 fields](data/fields.md#top-level-fields) | 0–2.6 each, 78.2 together | 0–2.4 each, 74.7 together | |
| **sum** | **578.2** | **340.8** | |

Six fields make up most of the cost (86 % at the baseline, 77 % on main):
`NeedDaemonReload`, `context.Exec`, `runtime.CGroup`, `context.CGroup` and the
two Service structs. Everything else is a few µs at most: names, states,
timestamps and dependency lists. Apart from `NeedDaemonReload`, the
differences between the two runs are within run-to-run variation.

### runtime.NeedDaemonReload

[Details](details/runtime.NeedDaemonReload.md).

260.2 µs/unit at the baseline, for a boolean that was `false` on every unit.
33.5 µs/unit on main, since [systemd#45554](https://github.com/systemd/systemd/pull/45554).

For each unit, the manager looks for drop-in directories under every
directory of the unit search path, bypassing its cache, and stats the unit
file and its drop-ins. That's about 770 syscalls per unit with the 17
directories of a user manager; most probe directories that don't exist. At
the baseline this field alone was about 43 % of a full `List()`, more than any
other field. On main, which checks with a single syscall whether a directory
exists before resolving it, it is about 9 %.

### context.Exec

[Details](details/context.Exec.md).

Total 100 µs/unit. The cost is spread out:

- `Limits` (the 16 `rlimit`s) costs 15.5 µs and `CapabilityBoundingSet`
  11.6 µs.
- The three image policies cost about 3.8 µs each.
- 58 more of the 140 fields are emitted for nearly every unit. Most are enums
  and booleans such as `ProtectSystem` or `PrivateTmp`, and they cost
  0.8–2.4 µs each, 76 µs together.

There is no single field to drop here. The cost is simply that `ExecContext`
is large and most of it is always emitted.

### runtime.CGroup

[Details](details/runtime.CGroup.md).

Total 90 µs/unit. Almost all of it is 15 counters, and each one has the same
price: **opening and reading a file**. Every counter is read from cgroupfs or
`/proc` on every call, for every unit, with no caching:

- `MemoryAvailable` costs 18.8 µs. It opens 4 files per unit: the
  `memory.current` of the unit and of every slice above it, and
  `/proc/1/cgroup`.
- `EffectiveTasksMax` costs 16.3 µs. It opens 6 files per unit:
  `threads-max`, `pid_max` and `/proc/1/cgroup`, twice.
- `MemoryCurrent`, `MemoryPeak`, the swap and zswap counters, `TasksCurrent`,
  `CPUUsageNSec` and the four `IO*` counters each open one file, and cost
  5.3–7.6 µs each. The four `IO*` counters each read the same `io.stat`.
- `EffectiveMemoryMax/High` cost 5.5 µs each, for `/proc/1/cgroup` and a
  failed open of the root `memory.max`.

Each file is 4–6 syscalls (`openat`, `fstat`, `ioctl`, `read`, `close`), and
each `openat` walks the full cgroupfs path, 11 components deep here. In a
profile of a `List()` that asks only for `runtime.CGroup`, 57 % of the
manager's time is spent in syscalls, 29 % in `openat` alone. The fields that
come from memory are cheap: `ID` costs 0.4 µs and `Path` 1.0 µs. Asking for
the cgroup of a unit is cheap; asking for its resource usage is not.

Because the price is file opens, anything that runs on every open adds to it
directly. Programs that hook file opens, such as BPF programs that check or
restrict file access, run once for each of the 23 files opened per unit. On
another machine with such programs, `runtime.CGroup` cost 260 µs/unit, about
3× what it costs here, while the median field cost only about 1.5× more
there, which is the difference in CPU speed.

### runtime.Service and context.Service

[Details](details/runtime.Service.md), [details](details/context.Service.md).

These are cheap: 13.0 and 14.2 µs/unit.

- The biggest fields are `ExecStartStatus` (2.5), `ExecMain` (2.5) and
  `ExecStart` (3.6), the objects with the command line, PIDs, exit status and
  timestamps.
- The other `Exec*Status` fields cost nothing here only because the test
  services have no `ExecStartPre=`, `ExecStop=`, etc. A field is omitted when
  unset, so its cost depends on the units that are loaded.

### Takeaways

- A client that needs only names and states pays about 5–10 µs per unit. The
  full reply costs about 355 µs per unit on main (600 at the baseline).
- On main, `context.Exec` and `runtime.CGroup` are the most expensive fields.
  Leaving out those two and `runtime.NeedDaemonReload` saves about 62 % of a
  full `List()` (74 % at the baseline).
- Inside `runtime.CGroup`, the expensive part is the resource counters, and
  each of them is a file open and read. The cgroup ID and path are almost
  free, so being able to ask for just those would pay off, even more on
  machines where programs hook file opens.
- Inside `context.Exec`, the cost is spread over many small fields. Filtering
  individual fields there gains little compared to skipping the whole
  object.

## Proposed improvements

Prototype patches that make the three most expensive objects cheaper without
changing their answers: `runtime.NeedDaemonReload`, `runtime.CGroup` and
`context.Exec`. Together they would take the sum of the top-level fields at the
baseline from 578 to about 272 µs/unit (−53 %), and a full `List()` of the 1000
units from 607 to about 301 ms (−50 %).

ndr-1 is merged, so on main the sum is 341 µs/unit and a full `List()` 355 ms.
The proposals that are still open would take main to about 264 µs/unit (−23 %)
and 278 ms (−22 %).

Every field they affect has a **still to go** column in
[`data/fields.md`](data/fields.md), with the totals in
[How much is left to go?](data/fields.md#how-much-is-left-to-go). The numbers
come from the same-session measurements in
[`data/proposals.json`](data/proposals.json).

### Cheaper runtime.NeedDaemonReload

[Details](details/runtime.NeedDaemonReload.md#making-it-cheaper).

`runtime.NeedDaemonReload` is the most expensive field, and most of its cost
is probing drop-in directories that don't exist. Three prototype patches in
[`patches/proposals/`](patches/proposals) make it cheaper without changing its
answers. Each one applies on top of the previous one:

1. [`ndr-1-access-before-chase.patch`](patches/proposals/ndr-1-access-before-chase.patch):
   check each candidate directory with one `access()` before calling
   `chase()`, which otherwise walks the path from `/` with three syscalls per
   component. Only a missing path takes the shortcut.
2. [`ndr-2-path-cache-when-unchanged.patch`](patches/proposals/ndr-2-path-cache-when-unchanged.patch):
   while the search path directories' modification times haven't changed
   since the manager built its path cache, look the candidates up in the cache
   instead of on disk. The directories systemd manages itself (generator,
   transient, control), which that check doesn't cover, are still probed on
   disk.
3. [`ndr-3-check-once-per-call.patch`](patches/proposals/ndr-3-check-once-per-call.patch):
   do that modification-time check once per `List()` call instead of once per
   unit.

Measured in the same VM session, with 1000 units and 31 rounds:

| build | NeedDaemonReload µs/unit | syscalls per unit | full `List()` |
|---|---:|---:|---:|
| baseline | 259.9 | 766 | 554 ms |
| + ndr-1 | 33.8 (−87 %) | 55 | 313 ms |
| + ndr-1, ndr-2 | 29.1 (−89 %) | 31 | 309 ms |
| + ndr-1, ndr-2, ndr-3 | 23.1 (−91 %) | 20 | 295 ms (−47 %) |

- **ndr-1 alone gets most of the gain**, with no change in behavior, in one
  function (`unit_file_add_dir()` in `src/shared/dropin.c`). It was merged as
  [systemd#45554](https://github.com/systemd/systemd/pull/45554), reworked
  during review: the check uses `chase_and_access()`, which also covers
  `--root`, and runs only when there is no path cache to consult. The run on
  main measures `runtime.NeedDaemonReload` at 33.5 µs/unit, in line with the
  33.8 measured here.
- **Same answers.** Each build passed the same checks, and gave the same
  answers as the baseline: no change, a drop-in in a search directory created
  after loading, a drop-in in the transient directory, a drop-in followed by a
  cache rebuild, and a modified drop-in.
- These are prototypes for discussion, not upstream code. They were built and
  tested in this VM only.

To reproduce, after `./run.sh`:

```sh
scripts/ndr-check.sh baseline results/ndr
git -C work/systemd apply patches/proposals/ndr-1-access-before-chase.patch
ninja -C work/build systemd varlinkctl
scripts/ndr-check.sh ndr-1 results/ndr
# ... same for ndr-2 and ndr-3, in order
```

`fetch.sh` doesn't remove the proposals. Revert them in reverse order with
`git -C work/systemd apply -R` before a normal `./run.sh`.

### Cheaper runtime.CGroup

[Details](details/runtime.CGroup.md#making-it-cheaper).

`runtime.CGroup` opens 23 files per unit, and 14 of those are repeated
reads or describe the whole machine. Four prototype patches in
[`patches/proposals/`](patches/proposals) remove them. They apply on top of
each other, independently of the `ndr-*` series:

1. [`cg-1-machine-values-once-per-call.patch`](patches/proposals/cg-1-machine-values-once-per-call.patch):
   `physical_memory()` and `system_tasks_max()` describe the machine, but
   were recomputed for every unit. `List()` now computes them once per call.
2. [`cg-2-io-stat-once-per-unit.patch`](patches/proposals/cg-2-io-stat-once-per-unit.patch):
   the four `IO*` fields read `io.stat` once together, not once each.
3. [`cg-3-memory-available-reads.patch`](patches/proposals/cg-3-memory-available-reads.patch):
   `MemoryAvailable` reads `memory.current` only at levels that have a memory
   limit, and a slice's value once per call.
4. [`cg-4-cg-get-attribute-without-stdio.patch`](patches/proposals/cg-4-cg-get-attribute-without-stdio.patch):
   `cg_get_attribute()` reads with one `read()` instead of through stdio:
   4 syscalls per file instead of 6.

Measured in the same VM session, with 1000 units and 31 rounds:

| build | `runtime.CGroup` µs/unit | files opened per unit | syscalls per unit |
|---|---:|---:|---:|
| baseline | 90.1 | 23 (+5 failed) | 130 |
| + cg-1 | 60.0 (−33 %) | 14 | 76 |
| + cg-1, cg-2 | 51.4 (−43 %) | 11 | 64 |
| + cg-1 … cg-3 | 46.0 (−49 %) | 9 | 52 |
| + cg-1 … cg-4 | 41.9 (−53 %) | 9 | 38 |

- **cg-1 gets the most.** `EffectiveTasksMax` goes from 15.4 to 0.7 µs/unit,
  and `EffectiveMemoryMax/High` from 5.5 to 0.6 each.
- **What's left is one file per live value.** That's nine files per unit:
  five memory counters, `cpu.stat`, `io.stat`, `pids.current`, and the
  unit's own `memory.current` for `MemoryAvailable`. cgroupfs has no way to
  read several of them at once.
- **Same answers.** For every build, all 1000 units gave the same values as
  the baseline (`scripts/cg-compare.py`). That's exact for paths, limits,
  IO counters and task counts, and the same medians for the memory and CPU
  values, which move between two managers. Changing `kernel.threads-max`
  showed up in `EffectiveTasksMax` in the very next call, so the per-call
  values don't go stale.
- About 48 µs/unit less is about 43 ms on a `List()` of 1000 units. The
  saving is bigger on machines where programs hook file opens, since it
  removes 14 of the 23 opens.

To reproduce, after `./run.sh`, use `scripts/cg-check.sh LABEL results/cg`
for each build and `scripts/cg-compare.py` to compare the dumps, as with the
`ndr-*` patches.

### Cheaper context.Exec

[Details](details/context.Exec.md#making-it-cheaper).

`context.Exec` is mostly JSON building rather than syscalls, but some of it
is the same work for every unit. Three prototype patches in
[`patches/proposals/`](patches/proposals) remove that work without changing
a byte of the output. They apply on top of the `cg-*` series, because ex-1
uses cg-1's per-call batch:

1. [`ex-1-process-values-once-per-call.patch`](patches/proposals/ex-1-process-values-once-per-call.patch):
   settings a unit doesn't set are reported as the manager's own (up to
   16 `getrlimit()`s, `getpriority()`, the scheduler and IO priority, the timer
   slack, `/proc/self/coredump_filter`). `List()` reads them once per call.
2. [`ex-2-limits-built-once.patch`](patches/proposals/ex-2-limits-built-once.patch):
   build the `Limits` object in one go instead of merging the 16 limits into
   it one at a time.
3. [`ex-3-reuse-repeated-json.patch`](patches/proposals/ex-3-reuse-repeated-json.patch):
   keep the JSON of the capability sets, the default image policy and the
   namespace lists, which nearly every unit shares, and reuse it.

Measured in the same VM session, with 1000 units and 31 rounds:

| build | `context.Exec` µs/unit | syscalls per unit |
|---|---:|---:|
| baseline (with the `cg-*` patches) | 100.0 | 26 |
| + ex-1 | 97.9 (−2 %) | 0 |
| + ex-1, ex-2 | 88.3 (−12 %) | 0 |
| + ex-1 … ex-3 | 79.2 (−21 %) | 0 |

- **The JSON matters more than the syscalls here.** ex-1 removes all 26
  syscalls but saves only about 2 µs, because they don't touch files. ex-2
  and ex-3 save about 19 µs: `Limits` goes from 15.7 to 7.6 µs/unit,
  `CapabilityBoundingSet` from 8.7 to 4.8, and each image policy from 3.9 to
  about 2.1.
- **Same output.** For every build, `context.Exec` of all 1000 units was
  byte-for-byte the same as the baseline (`scripts/object-compare.py`).
- The baseline measured again after the series gave 101.0 µs/unit, so the
  gain isn't drift.

To reproduce: `scripts/object-check.sh context.Exec ExecContext LABEL results/ex`
for each build, and `scripts/object-compare.py` to compare the dumps.

## Field details

One page per nested object and expensive field. Each says what the field
shows, where the time goes (in-memory JSON, cgroupfs reads, filesystem probes,
syscalls), and the syscall counts from `strace -c` on the test manager:

| page | µs/unit | where the time goes |
|---|---:|---|
| [runtime.NeedDaemonReload](details/runtime.NeedDaemonReload.md) | 260 | probes every drop-in directory candidate on the unit search path |
| [context.Exec](details/context.Exec.md) | 100 | 140 fields; `Limits` calls `getrlimit()` 14×; fallbacks query the manager's own settings |
| [runtime.CGroup](details/runtime.CGroup.md) | 90 | opens and reads 23 cgroupfs and `/proc` files per unit |
| [context.CGroup](details/context.CGroup.md) | 20 | about 20 always-emitted settings, pure JSON |
| [context.Service](details/context.Service.md) | 14 | command lines plus 16 always-emitted settings |
| [runtime.Service](details/runtime.Service.md) | 13 | exec status objects; `MainPID` costs a `name_to_handle_at()` |
| [context.Kill](details/context.Kill.md) | 3 | 7 scalars |

## Caveats

- **Not fully isolated from the host.**
  - The mount, device and swap units (about 100 here) come from the host and
    count towards the 1000. Mount and swap units have their own
    `context.Exec` and `context.CGroup`.
  - The host's kernel and CPUs are shared, so other load adds noise.
  - Values within a few tenths of a µs of zero are noise.
  - Three runs in the same VM gave the same order. The big top-level fields
    moved by a few percent between runs; single `runtime.CGroup` counters
    moved by up to about 30 %.
- **This is a user manager, not PID 1.** The system manager lists a different
  mix of units, and its services usually have much bigger `ExecContext`s. The
  per-field costs carry over; the totals depend on the units.
- **Syscall fields depend on the machine.** `runtime.CGroup` and
  `runtime.NeedDaemonReload` depend on the kernel and filesystem more than
  on the build.
  - `runtime.CGroup` is mostly file opens and reads, so programs that hook
    file opens (such as BPF programs that check or restrict file access) make
    it much more expensive. On one such machine it cost about 3× more than
    here, against about 1.5× for the median field.
  - `runtime.NeedDaemonReload` makes even more syscalls, but its probes are
    lookups that fail with `ENOENT` or `O_PATH` opens. Neither runs the
    file-open hooks, so those programs barely affect it.
- **The patch is a measurement hack.** It is not what #45017 proposes; the PR
  filters only top-level fields.
- **The inner-field filter only filters the output.**
  - Values that the C code computes as plain arguments to `sd_json_buildo()`
    are computed whether or not they are emitted, so their cost lands in the
    section's "empty object" baseline instead of on a field.
  - Callbacks only run when their field is emitted, so their cost is
    attributed correctly.
  - Each inner field is measured alone, so each row also carries the fixed
    cost of a non-empty object, which the whole object pays only once.
  - The two effects pull in opposite directions, so the rows of a section
    don't add up to its top-level cost. Here they add up to more:
    115 µs/unit against 100 for `context.Exec`, and 121 against 90 for
    `runtime.CGroup`.
- **The pinned commit may move.** `SYSTEMD_REF` in `config.sh` points at the
  #45017 branch of `aleivag/systemd`. If that branch is rewritten, point it
  at a commit that still exists.

## Files

| path | what |
|---|---|
| `config.sh` | all settings (commit, patch set, build type, `UNITS`, `ROUNDS`, paths) |
| `run.sh` | runs every step and writes `results/<timestamp>/` |
| `scripts/fetch.sh` | fetches the pinned commit into `work/systemd` and applies the patch |
| `scripts/build.sh` | builds `systemd` and `varlinkctl` in `work/build` |
| `scripts/start-manager.sh` | starts the test manager in its namespace, with runtime directory `/tmp/ulbench-$UID`, and adds the services |
| `scripts/bench.py` | the measurement, writes `bench.json` |
| `scripts/report.py` | `bench.json` + `meta.json` → `report.md` |
| `scripts/fields.py` | baseline and main `bench.json` → a table of every field (`data/fields.md`), linking `details/` |
| `details/` | one page per nested object and expensive field: what it shows and where the time goes |
| `scripts/stop-manager.sh` | stops the test manager and removes its runtime directory |
| `patches/` | the measurement-only patch |
| `patches/main/` | #45017 rebased onto upstream main, and the measurement patch adapted to it; select with `PATCHES=` |
| `patches/proposals/` | prototype patches that make `runtime.NeedDaemonReload`, `runtime.CGroup` and `context.Exec` cheaper; not applied by `fetch.sh` |
| `data/proposals.json` | same-session measurements of the proposals, and which are merged; the **still to go** column of `data/fields.md` |
| `scripts/ndr-check.sh` | measures `runtime.NeedDaemonReload` on the current build, counts its syscalls and checks its answers |
| `scripts/cg-check.sh`, `scripts/cg-compare.py` | the same for `runtime.CGroup` and its inner fields; compare the values of two builds |
| `scripts/object-check.sh`, `scripts/object-compare.py` | the same for any nested object, with an exact comparison (for `context.*`) |
| `data/` | the baseline run; `data/fields.md` has every field at the baseline and on main |
| `data/main/` | the run on upstream main |
