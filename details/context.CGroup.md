# `context.CGroup`

[← all fields](../data/fields.md#inside-contextcgroup) · [README](../README.md)

| | |
|---|---:|
| µs/unit | 19.8 |
| units with it | 919 of 1000 |
| fields in the object | 71 |
| syscalls per unit | 0 |

## What it shows

The `CGroupContext`: the resource-control *settings* of the unit, as written in
its unit file. These are not the live values; those are in
[`runtime.CGroup`](runtime.CGroup.md).

- slice
- accounting switches
- CPU, memory, IO and tasks limits and weights
- device policy
- IP and socket-bind access lists, BPF programs
- delegation
- pressure watch settings
- `ManagedOOM*` settings

Every unit type that has a cgroup has one: services, mounts, swaps, sockets,
slices and scopes.

## Why it costs what it costs

It's pure in-memory JSON building with no syscalls, so the cost is just the
number of fields emitted.

- **About 20 fields appear on almost every unit**, because they always report a
  value even at their default: `Slice`, the `*Accounting` switches,
  `DevicePolicy`, `Delegate`, `*PressureWatch` and `*PressureThresholdUSec`,
  `ManagedOOM*`, `CoredumpReceive`, `CPUSetPartition`,
  `MemoryZSwapWriteback`. Here `MemoryMax` also appears, since the test
  services set `MemoryMax=1G`. Each costs 0.5–1.6 µs, most of them 0.6–0.9 µs, 17 µs together.
- **The other ~50 fields are omitted when unset**: weights, other limits,
  device lists, IP lists, BPF programs, `Startup*`. They cost nothing here.
- **The remaining 2–3 µs** is the object itself plus a few arguments computed
  whether or not they are emitted, such as `unit_slice_name()`.

## Notes

- **About 0.7 µs is the floor.** That's about what any emitted scalar costs:
  allocating the JSON value and its key, inserting it, serializing it,
  writing it and parsing it on the client. It's cheap per field but adds up
  over 20 fields and 1000 units.
- **Units with heavy settings cost more.** Long `DeviceAllow=`,
  `IPAddressAllow=` or IO device limit lists would add proportionally.
