# `runtime.CGroup`

[← all fields](../data/fields.md#inside-runtimecgroup) · [README](../README.md)

| | |
|---|---:|
| µs/unit | 260.3 |
| units with it | 795 of 1000 |
| syscalls per unit | ~100 (24 files opened) |

## What it shows

The live state of the unit's cgroup:

- **Identity:** the cgroup `ID` and `Path`.
- **Current resource usage:** memory, swap and zswap (current and peak), CPU
  time, number of tasks, IO bytes and operations, IP traffic.
- **Effective limits:** `MemoryAvailable`, `EffectiveMemoryMax/High`,
  `EffectiveTasksMax`, `EffectiveCPUs`, `EffectiveMemoryNodes`.
- **OOM kill counters.**

It is present on units with a realized cgroup. Here those are the 793 running
services plus the slices and `init.scope`.

## Why it costs what it costs

Almost all of it is the counters. Each one is read from cgroupfs or `/proc`
on every call, with no caching (`src/core/cgroup.c`). `ID`, `Path` and the
OOM counters come from memory and are nearly free.

| field | µs/unit | what it reads per unit | files opened per unit |
|---|---:|---|---:|
| `MemoryAvailable` | 46.0 | `memory.current` of the unit and of every slice above it, plus `/proc/self/cgroup` and the root `memory.max` (via `physical_memory()`) | 5 |
| `EffectiveTasksMax` | 21.9 | `/proc/sys/kernel/threads-max`, `/proc/sys/kernel/pid_max`, `/proc/self/cgroup`, root `pids.max` (via `system_tasks_max()`) | 4 |
| `CPUUsageNSec` | 19.9 | `cpu.stat` (`usage_usec`) | 1 |
| `IOReadBytes`, `IOReadOperations`, `IOWriteBytes`, `IOWriteOperations` | 18.4–18.9 each | `io.stat`, parsed in full, once per field | 1 each |
| `TasksCurrent` | 14.0 | `pids.current` | 1 |
| `MemoryCurrent`, `MemoryPeak`, `MemorySwapCurrent`, `MemorySwapPeak`, `MemoryZSwapCurrent` | 13.9–14.8 each | `memory.current`, `memory.peak`, `memory.swap.current`, ... | 1 each |
| `EffectiveMemoryMax`, `EffectiveMemoryHigh` | 9.1–9.2 each | `/proc/self/cgroup` and the root `memory.max` (via `physical_memory()`); the unit and slice limits come from memory | 2 each |
| `Path` | 1.2 | memory | 0 |
| `ManagedOOMKills`, `OOMKills`, `ID` | 0.7 each | memory | 0 |
| `IP*` | 0 | BPF maps, only with `IPAccounting=yes` (not set here) | 0 |
| `EffectiveCPUs`, `EffectiveMemoryNodes` | 0 | `cpuset.*.effective`, only when the cpuset controller is enabled (not here) | 0 |

Each file is an `openat`, two `read`s, an `fstat` and a `close`, which costs
about 14 µs per unit. The file counts come from `strace -c` on the test
manager during a `List()` that asks for that field only.

## Notes

- **The ID and the usage are very different costs.** The cgroup `ID`/`Path`
  cost about 2 µs/unit; the counters cost 260. A client that only wants to
  know *where* a unit is would pay over 100× too much if it could only ask
  for the whole object.
- **Some of the work is the same for every unit.**
  - `physical_memory()` and `system_tasks_max()` describe the machine, not
    the unit. They are recomputed for every unit, by `MemoryAvailable`,
    `EffectiveMemoryMax/High` and `EffectiveTasksMax`.
  - The slices' `memory.current` is re-read for every unit below them.
- **`io.stat` is read four times per unit**, once per IO field, although one
  read has all four values.
- **The costs depend on the kernel.** These are cgroupfs reads, so they
  depend on the kernel and the cgroup tree more than on systemd's build.
