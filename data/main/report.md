# io.systemd.Unit.List: cost per field, per unit

| | |
|---|---|
| date | `2026-12-23T16:45:28Z` |
| systemd | `https://github.com/systemd/systemd @ a5a28b920e9e90a463558b181ea090a183fe316d` |
| patches | `0000-unit-list-fields-45017-rebased.patch 0001-bench-inner-field-filter.patch` |
| buildtype | `debugoptimized` |
| kernel | `7.2.11-300.fc45.aarch64` |
| cpu | `-` |
| cpus | `8` |

1000 units, 31 rounds. Full List: 354.9 ms; `fields: ["context.ID"]` only: 5.4 ms.

Each value is the median, over 31 back-to-back pairs, of (request with the field − the same request without it), divided by 1000. 1 µs/unit = 1 ms on the whole List call. Values within a few tenths of a µs of zero are noise.

"units with it" is how many of the 1000 units carry the field in a full reply: a field costs nothing on units where it is omitted, so its cost depends on what is loaded.

## Top-level fields

`fields: ["context.ID", <field>]` vs `fields: ["context.ID"]`.

| field | µs/unit | units with it |
|---|---:|---:|
| `context.Exec` | 99.8 | 916 |
| `runtime.CGroup` | 85.8 | 890 |
| `runtime.NeedDaemonReload` | 33.5 | 1000 |
| `context.CGroup` | 18.0 | 919 |
| `context.Service` | 13.6 | 887 |
| `runtime.Service` | 12.1 | 887 |
| `context.Kill` | 3.2 | 917 |
| `context.Before` | 2.4 | 907 |
| `context.After` | 2.4 | 921 |
| `runtime.InactiveExitTimestamp` | 2.3 | 995 |
| `runtime.StateChangeTimestamp` | 2.1 | 995 |
| `runtime.ActiveEnterTimestamp` | 2.1 | 995 |
| `runtime.CanLiveMount` | 2.1 | 1000 |
| `runtime.ConditionTimestamp` | 2.1 | 893 |
| `runtime.AssertTimestamp` | 2.0 | 893 |
| `runtime.InvocationID` | 1.7 | 988 |
| `runtime.LoadState` | 1.6 | 1000 |
| `context.StartLimit` | 1.6 | 1000 |
| `runtime.CanFreeze` | 1.6 | 1000 |
| `runtime.FreezerState` | 1.5 | 1000 |
| `runtime.AssertResult` | 1.5 | 1000 |
| `runtime.ConditionResult` | 1.5 | 1000 |
| `runtime.CanIsolate` | 1.5 | 1000 |
| `runtime.ActiveState` | 1.5 | 1000 |
| `runtime.SubState` | 1.5 | 1000 |
| `runtime.CanStart` | 1.4 | 1000 |
| `runtime.UnitFileState` | 1.4 | 894 |
| `runtime.CanReload` | 1.4 | 1000 |
| `runtime.CanStop` | 1.4 | 1000 |
| `context.Requires` | 1.3 | 919 |
| `context.FragmentPath` | 1.3 | 894 |
| `context.Conflicts` | 1.3 | 893 |
| `context.Description` | 1.2 | 996 |
| `context.CollectMode` | 1.2 | 1000 |
| `context.DebugInvocation` | 1.0 | 1000 |
| `context.RequiresMountsFor` | 1.0 | 915 |
| `context.DefaultDependencies` | 1.0 | 1000 |
| `context.SurviveFinalKillSignal` | 1.0 | 1000 |
| `context.AllowIsolate` | 1.0 | 1000 |
| `context.RefuseManualStop` | 0.9 | 1000 |
| `context.Type` | 0.9 | 1000 |
| `context.RefuseManualStart` | 0.9 | 1000 |
| `context.StopWhenUnneeded` | 0.9 | 1000 |
| `context.Transient` | 0.9 | 1000 |
| `context.OnSuccessJobMode` | 0.9 | 1000 |
| `context.OnFailureJobMode` | 0.9 | 1000 |
| `context.Perpetual` | 0.9 | 1000 |
| `context.RequiredBy` | 0.7 | 3 |
| `context.IgnoreOnIsolate` | 0.7 | 1000 |
| `runtime.Following` | 0.6 | 55 |
| `runtime.Mount` | 0.6 | 25 |
| `runtime.Timer` | 0.6 | 0 |
| `runtime.InactiveEnterTimestamp` | 0.6 | 0 |
| `runtime.Swap` | 0.6 | 4 |
| `context.ConflictedBy` | 0.6 | 1 |
| `runtime.ActivationDetails` | 0.5 | 0 |
| `runtime.CanClean` | 0.5 | 0 |
| `runtime.ActiveExitTimestamp` | 0.5 | 0 |
| `runtime.Socket` | 0.5 | 0 |
| `runtime.Path` | 0.5 | 0 |
| `runtime.JobId` | 0.5 | 0 |
| `runtime.Markers` | 0.5 | 0 |
| `runtime.Automount` | 0.5 | 0 |
| `runtime.Scope` | 0.5 | 1 |
| `context.OnSuccessOf` | 0.4 | 0 |
| `context.OnFailureOf` | 0.3 | 0 |
| `context.OnSuccess` | 0.3 | 0 |
| `context.Mount` | 0.3 | 25 |
| `context.Wants` | 0.3 | 10 |
| `context.Upholds` | 0.3 | 0 |
| `context.ReloadPropagatedFrom` | 0.3 | 0 |
| `context.PropagatesReloadTo` | 0.3 | 0 |
| `context.ConsistsOf` | 0.2 | 0 |
| `context.PropagatesStopTo` | 0.2 | 0 |
| `context.UpheldBy` | 0.2 | 0 |
| `context.OnFailure` | 0.2 | 0 |
| `context.StopPropagatedFrom` | 0.2 | 0 |
| `context.BoundBy` | 0.2 | 0 |
| `context.BindsTo` | 0.2 | 0 |
| `context.PartOf` | 0.2 | 0 |
| `context.WantedBy` | 0.2 | 7 |
| `context.JoinsNamespaceOf` | 0.2 | 0 |
| `context.TriggeredBy` | 0.2 | 0 |
| `context.Triggers` | 0.2 | 0 |
| `context.RequisiteOf` | 0.2 | 0 |
| `context.JobRunningTimeoutUSec` | 0.2 | 71 |
| `context.WantsMountsFor` | 0.2 | 29 |
| `context.Requisite` | 0.2 | 0 |
| `context.Swap` | 0.1 | 4 |
| `context.JobTimeoutUSec` | 0.1 | 0 |
| `context.JobTimeoutRebootArgument` | 0.1 | 0 |
| `context.SuccessActionExitStatus` | 0.1 | 0 |
| `context.AccessSELinuxContext` | 0.1 | 7 |
| `context.FailureAction` | 0.1 | 0 |
| `context.FailureActionExitStatus` | 0.1 | 0 |
| `context.StartLimitAction` | 0.1 | 0 |
| `context.Timer` | 0.1 | 0 |
| `context.Documentation` | 0.1 | 9 |
| `context.DropInPaths` | 0.1 | 0 |
| `context.Socket` | 0.1 | 0 |
| `context.Conditions` | 0.1 | 0 |
| `context.JobTimeoutAction` | 0.1 | 0 |
| `context.Names` | 0.1 | 0 |
| `context.Tags` | 0.1 | 0 |
| `context.SourcePath` | 0.1 | 24 |
| `context.Automount` | 0.1 | 0 |
| `context.Scope` | 0.1 | 1 |
| `context.Path` | 0.1 | 0 |
| `context.RebootArgument` | 0.1 | 0 |
| `context.UnitFilePreset` | 0.1 | 7 |
| `context.SuccessAction` | 0.1 | 0 |
| `context.Asserts` | 0.1 | 0 |
| `context.ID` | 0.1 | 1000 |

## Inside `runtime.Service`

`fields: ["context.ID", "runtime.Service"]` with `runtime.Service` reduced to <field> vs reduced to an empty object. Sum of the rows: 7.8 µs/unit.

| field | µs/unit | units with it |
|---|---:|---:|
| `ExecStartStatus` | 2.5 | 887 |
| `ExecMain` | 2.2 | 887 |
| `MainPID` | 1.1 | 887 |
| `StatusErrno` | 0.3 | 887 |
| `LiveMountResult` | 0.3 | 887 |
| `TimeoutAbortUSec` | 0.3 | 887 |
| `CleanResult` | 0.3 | 887 |
| `RestartUSecNext` | 0.2 | 887 |
| `ReloadResult` | 0.2 | 887 |
| `Result` | 0.2 | 887 |
| `UID` | 0.0 | 0 |
| `NRestarts` | 0.0 | 0 |
| `StatusBusError` | 0.0 | 0 |
| `ExecReloadStatus` | 0.0 | 0 |
| `NFileDescriptorStore` | 0.0 | 0 |
| `ExecStartPostStatus` | 0.0 | 0 |
| `ExecStopStatus` | 0.0 | 0 |
| `ExecStartPreStatus` | 0.0 | 0 |
| `ControlPID` | 0.0 | 0 |
| `StatusVarlinkError` | 0.0 | 0 |
| `ExecReloadPostStatus` | 0.0 | 0 |
| `GID` | -0.0 | 0 |
| `NConsecutiveRestarts` | -0.0 | 0 |
| `ExecConditionStatus` | -0.0 | 0 |
| `StatusText` | -0.0 | 0 |
| `ExecStopPostStatus` | -0.0 | 0 |

## Inside `context.Service`

`fields: ["context.ID", "context.Service"]` with `context.Service` reduced to <field> vs reduced to an empty object. Sum of the rows: 12.5 µs/unit.

| field | µs/unit | units with it |
|---|---:|---:|
| `ExecStart` | 3.0 | 887 |
| `FileDescriptorStorePreserve` | 0.7 | 887 |
| `TimeoutStopFailureMode` | 0.6 | 887 |
| `RootDirectoryStartOnly` | 0.6 | 887 |
| `RestartUSec` | 0.6 | 887 |
| `TimeoutStartFailureMode` | 0.6 | 887 |
| `RemainAfterExit` | 0.6 | 887 |
| `RestartMode` | 0.6 | 887 |
| `StabilityUSec` | 0.6 | 887 |
| `NotifyAccess` | 0.6 | 887 |
| `ReloadSignal` | 0.6 | 887 |
| `GuessMainPID` | 0.6 | 887 |
| `OOMPolicy` | 0.6 | 887 |
| `TimeoutStartUSec` | 0.5 | 887 |
| `TimeoutStopUSec` | 0.5 | 887 |
| `ExitType` | 0.5 | 887 |
| `Restart` | 0.5 | 887 |
| `Type` | 0.5 | 887 |
| `RuntimeRandomizedExtraUSec` | 0.1 | 0 |
| `ExecStartPost` | 0.0 | 0 |
| `RuntimeMaxUSec` | 0.0 | 0 |
| `RefreshOnReload` | 0.0 | 0 |
| `RestartForceExitStatus` | 0.0 | 0 |
| `BusName` | 0.0 | 0 |
| `StandardInputFileDescriptor` | 0.0 | 0 |
| `SuccessExitStatus` | 0.0 | 0 |
| `ExtraFileDescriptorNames` | 0.0 | 0 |
| `StandardOutputFileDescriptor` | 0.0 | 0 |
| `ExecCondition` | 0.0 | 0 |
| `PIDFile` | 0.0 | 0 |
| `ExecStartPre` | 0.0 | 0 |
| `StandardErrorFileDescriptor` | -0.0 | 0 |
| `RestartMaxDelayUSec` | -0.0 | 0 |
| `ExecReloadPost` | -0.0 | 0 |
| `OpenFile` | -0.0 | 0 |
| `RestartPreventExitStatus` | -0.0 | 0 |
| `ExecReload` | -0.0 | 0 |
| `RestartSteps` | -0.0 | 0 |
| `WatchdogUSec` | -0.0 | 0 |
| `RestartRandomizedDelayUSec` | -0.0 | 0 |
| `FileDescriptorStoreMax` | -0.0 | 0 |
| `USBFunctionStrings` | -0.0 | 0 |
| `USBFunctionDescriptors` | -0.0 | 0 |
| `ExecStop` | -0.0 | 0 |
| `RestartMaxConsecutive` | -0.0 | 0 |
| `ExecStopPost` | -0.1 | 0 |

## Inside `runtime.CGroup`

`fields: ["context.ID", "runtime.CGroup"]` with `runtime.CGroup` reduced to <field> vs reduced to an empty object. Sum of the rows: 107.7 µs/unit.

| field | µs/unit | units with it |
|---|---:|---:|
| `EffectiveTasksMax` | 16.1 | 890 |
| `MemoryAvailable` | 16.0 | 890 |
| `TasksCurrent` | 6.7 | 890 |
| `CPUUsageNSec` | 6.3 | 890 |
| `IOWriteBytes` | 5.9 | 890 |
| `IOReadBytes` | 5.9 | 890 |
| `IOWriteOperations` | 5.6 | 890 |
| `MemoryZSwapCurrent` | 5.6 | 890 |
| `IOReadOperations` | 5.5 | 890 |
| `MemoryCurrent` | 5.5 | 890 |
| `MemoryPeak` | 5.5 | 890 |
| `MemorySwapPeak` | 5.5 | 890 |
| `MemorySwapCurrent` | 5.4 | 890 |
| `EffectiveMemoryHigh` | 4.8 | 890 |
| `EffectiveMemoryMax` | 4.8 | 890 |
| `Path` | 0.8 | 890 |
| `OOMKills` | 0.6 | 890 |
| `ManagedOOMKills` | 0.5 | 890 |
| `ID` | 0.5 | 890 |
| `IPEgressPackets` | 0.1 | 0 |
| `IPEgressBytes` | 0.1 | 0 |
| `IPIngressBytes` | 0.0 | 0 |
| `IPIngressPackets` | 0.0 | 0 |
| `EffectiveCPUs` | 0.0 | 0 |
| `EffectiveMemoryNodes` | 0.0 | 0 |

## Inside `context.CGroup`

`fields: ["context.ID", "context.CGroup"]` with `context.CGroup` reduced to <field> vs reduced to an empty object. Sum of the rows: 16.2 µs/unit.

| field | µs/unit | units with it |
|---|---:|---:|
| `TasksMax` | 1.1 | 917 |
| `ManagedOOMMemoryPressure` | 0.9 | 919 |
| `MemoryZSwapWriteback` | 0.9 | 919 |
| `IOPressureThresholdUSec` | 0.9 | 919 |
| `MemoryPressureThresholdUSec` | 0.9 | 919 |
| `MemoryPressureWatch` | 0.9 | 919 |
| `ManagedOOMPreference` | 0.8 | 919 |
| `IOPressureWatch` | 0.8 | 919 |
| `CPUPressureThresholdUSec` | 0.8 | 919 |
| `ManagedOOMSwap` | 0.8 | 919 |
| `DevicePolicy` | 0.7 | 919 |
| `CPUPressureWatch` | 0.7 | 919 |
| `MemoryMax` | 0.7 | 887 |
| `IPAccounting` | 0.7 | 919 |
| `Slice` | 0.7 | 918 |
| `CoredumpReceive` | 0.7 | 919 |
| `MemoryAccounting` | 0.7 | 919 |
| `Delegate` | 0.6 | 919 |
| `IOAccounting` | 0.6 | 919 |
| `TasksAccounting` | 0.6 | 919 |
| `CPUSetPartition` | 0.6 | 919 |
| `MemoryHigh` | 0.1 | 0 |
| `BindNetworkInterface` | 0.1 | 0 |
| `ManagedOOMMemoryPressureDurationUSec` | 0.1 | 0 |
| `IOReadBandwidthMax` | 0.0 | 0 |
| `StartupCPUWeight` | 0.0 | 0 |
| `OOMRules` | 0.0 | 0 |
| `StartupMemoryMax` | 0.0 | 0 |
| `SocketBindAllow` | 0.0 | 0 |
| `IOReadIOPSMax` | 0.0 | 0 |
| `ManagedOOMMemoryPressureLimit` | 0.0 | 0 |
| `DelegateControllers` | 0.0 | 0 |
| `MemoryMaxScale` | 0.0 | 0 |
| `DisableControllers` | 0.0 | 0 |
| `MemoryHighScale` | 0.0 | 0 |
| `NFTSet` | 0.0 | 0 |
| `IOWeight` | 0.0 | 0 |
| `IPAddressAllow` | 0.0 | 0 |
| `AllowedMemoryNodes` | 0.0 | 0 |
| `RestrictNetworkInterfaces` | 0.0 | 0 |
| `StartupMemoryHigh` | 0.0 | 0 |
| `MemoryMin` | 0.0 | 0 |
| `TasksMaxScale` | 0.0 | 0 |
| `IPIngressFilterPath` | 0.0 | 0 |
| `IOWriteBandwidthMax` | 0.0 | 0 |
| `SocketBindDeny` | 0.0 | 0 |
| `IODeviceWeight` | 0.0 | 0 |
| `StartupMemorySwapMax` | 0.0 | 0 |
| `StartupIOWeight` | -0.0 | 0 |
| `MemoryZSwapMaxScale` | -0.0 | 0 |
| `AllowedCPUs` | -0.0 | 0 |
| `MemoryMinScale` | -0.0 | 0 |
| `IPEgressFilterPath` | -0.0 | 0 |
| `MemoryZSwapMax` | -0.0 | 0 |
| `StartupMemoryZSwapMax` | -0.0 | 0 |
| `CPUQuotaPerSecUSec` | -0.0 | 0 |
| `MemorySwapMaxScale` | -0.0 | 0 |
| `BPFProgram` | -0.0 | 0 |
| `DeviceAllow` | -0.0 | 0 |
| `IOWriteIOPSMax` | -0.0 | 0 |
| `MemoryLow` | -0.0 | 0 |
| `MemorySwapMax` | -0.0 | 0 |
| `StartupAllowedCPUs` | -0.0 | 0 |
| `IODeviceLatencyTargetUSec` | -0.0 | 0 |
| `StartupAllowedMemoryNodes` | -0.0 | 0 |
| `MemoryLowScale` | -0.0 | 0 |
| `DelegateSubgroup` | -0.0 | 0 |
| `IPAddressDeny` | -0.1 | 0 |
| `CPUWeight` | -0.1 | 1 |
| `StartupMemoryLow` | -0.1 | 0 |
| `CPUQuotaPeriodUSec` | -0.1 | 0 |

## Inside `context.Kill`

`fields: ["context.ID", "context.Kill"]` with `context.Kill` reduced to <field> vs reduced to an empty object. Sum of the rows: 2.2 µs/unit.

| field | µs/unit | units with it |
|---|---:|---:|
| `KillMode` | 0.4 | 917 |
| `FinalKillSignal` | 0.3 | 917 |
| `WatchdogSignal` | 0.3 | 917 |
| `RestartKillSignal` | 0.3 | 917 |
| `KillSignal` | 0.3 | 917 |
| `SendSIGHUP` | 0.3 | 917 |
| `SendSIGKILL` | 0.2 | 917 |

## Inside `context.Exec`

`fields: ["context.ID", "context.Exec"]` with `context.Exec` reduced to <field> vs reduced to an empty object. Sum of the rows: 112.7 µs/unit.

| field | µs/unit | units with it |
|---|---:|---:|
| `Limits` | 15.6 | 916 |
| `CapabilityBoundingSet` | 8.4 | 916 |
| `RootImagePolicy` | 3.7 | 916 |
| `MountImagePolicy` | 3.7 | 916 |
| `ExtensionImagePolicy` | 3.6 | 916 |
| `RestrictNamespaces` | 2.2 | 916 |
| `DelegateNamespaces` | 2.1 | 916 |
| `LogLevelMax` | 1.6 | 916 |
| `WorkingDirectory` | 1.6 | 916 |
| `CPUSchedulingPolicy` | 1.6 | 916 |
| `RuntimeDirectoryPreserve` | 1.6 | 916 |
| `IOSchedulingClass` | 1.6 | 916 |
| `ProtectKernelLogs` | 1.6 | 916 |
| `RestrictSUIDSGID` | 1.5 | 916 |
| `ProtectHostname` | 1.4 | 916 |
| `NoNewPrivileges` | 1.4 | 916 |
| `ProtectControlGroups` | 1.4 | 916 |
| `SyslogLevelPrefix` | 1.4 | 916 |
| `RestrictRealtime` | 1.4 | 916 |
| `MemoryDenyWriteExecute` | 1.4 | 916 |
| `StandardInput` | 1.4 | 916 |
| `OOMScoreAdjust` | 1.4 | 916 |
| `ProtectKernelModules` | 1.4 | 916 |
| `PrivateDevices` | 1.4 | 916 |
| `UtmpMode` | 1.4 | 916 |
| `PrivatePIDs` | 1.4 | 916 |
| `CPUSchedulingPriority` | 1.4 | 916 |
| `PrivateUsers` | 1.3 | 916 |
| `ProtectKernelTunables` | 1.3 | 916 |
| `PrivatePBF` | 1.3 | 916 |
| `MemoryTHP` | 1.3 | 916 |
| `StandardOutput` | 1.3 | 916 |
| `PrivateIPC` | 1.3 | 916 |
| `SyslogFacility` | 1.3 | 916 |
| `PrivateNetwork` | 1.3 | 916 |
| `ProtectProc` | 1.3 | 916 |
| `ProtectSystem` | 1.3 | 916 |
| `PrivateTmp` | 1.3 | 916 |
| `StandardError` | 1.3 | 916 |
| `SystemCallErrorNumber` | 1.3 | 916 |
| `LockPersonality` | 1.3 | 916 |
| `RootEphemeral` | 1.3 | 916 |
| `RemoveIPC` | 1.3 | 916 |
| `ProtectHome` | 1.3 | 916 |
| `Environment` | 1.3 | 887 |
| `ProtectClock` | 1.3 | 916 |
| `ProcSubset` | 1.2 | 916 |
| `BPFDelegatePrograms` | 1.2 | 916 |
| `KeyringMode` | 1.2 | 916 |
| `IOSchedulingPriority` | 1.2 | 916 |
| `SyslogLevel` | 1.2 | 916 |
| `MountAPIVFS` | 1.2 | 916 |
| `Nice` | 1.2 | 916 |
| `BPFDelegateCommands` | 1.2 | 916 |
| `IgnoreSIGPIPE` | 1.2 | 916 |
| `BPFDelegateAttachments` | 1.1 | 916 |
| `TimerSlackNSec` | 1.1 | 916 |
| `BindLogSockets` | 1.1 | 916 |
| `DynamicUser` | 1.1 | 916 |
| `BPFDelegateMaps` | 1.0 | 916 |
| `CoredumpFilter` | 1.0 | 916 |
| `CPUSchedulingResetOnFork` | 0.9 | 916 |
| `UMask` | 0.9 | 916 |
| `SecureBits` | 0.1 | 0 |
| `SystemCallFilter` | 0.1 | 0 |
| `SmackProcessLabel` | 0.1 | 0 |
| `RootVerity` | 0.1 | 0 |
| `RootImageOptions` | 0.1 | 0 |
| `SystemCallArchitectures` | 0.1 | 0 |
| `AppArmorProfile` | 0.1 | 0 |
| `SystemCallLog` | 0.1 | 0 |
| `StandardInputFileDescriptorName` | 0.1 | 0 |
| `StandardOutputFileDescriptorName` | 0.1 | 0 |
| `RootMStack` | 0.1 | 0 |
| `RootHashPath` | 0.1 | 0 |
| `RestrictAddressFamilies` | 0.0 | 0 |
| `UnsetEnvironment` | 0.0 | 0 |
| `MountImages` | 0.0 | 0 |
| `TimeoutCleanUSec` | 0.0 | 0 |
| `User` | 0.0 | 0 |
| `SetCredential` | 0.0 | 0 |
| `Group` | 0.0 | 0 |
| `TemporaryFileSystem` | 0.0 | 0 |
| `RootImage` | 0.0 | 0 |
| `NetworkNamespacePath` | 0.0 | 0 |
| `MountFlags` | 0.0 | 0 |
| `CacheDirectory` | 0.0 | 0 |
| `RuntimeDirectory` | 0.0 | 0 |
| `LogFilterPatterns` | 0.0 | 0 |
| `PassEnvironment` | 0.0 | 0 |
| `AmbientCapabilities` | 0.0 | 0 |
| `BindReadOnlyPaths` | 0.0 | 0 |
| `RootHash` | 0.0 | 0 |
| `NUMAMask` | 0.0 | 0 |
| `SetCredentialEncrypted` | 0.0 | 0 |
| `TTYPath` | 0.0 | 0 |
| `PrivateMounts` | 0.0 | 0 |
| `ConfigurationDirectory` | 0.0 | 0 |
| `ImportCredential` | 0.0 | 0 |
| `ExecSearchPath` | 0.0 | 0 |
| `MemoryKSM` | 0.0 | 0 |
| `ExecPaths` | 0.0 | 0 |
| `LogRateLimit` | 0.0 | 0 |
| `LoadCredentialEncrypted` | 0.0 | 0 |
| `TTYVTDisallocate` | 0.0 | 0 |
| `IPCNamespacePath` | 0.0 | 0 |
| `IOUringFilter` | 0.0 | 0 |
| `RootHashSignaturePath` | -0.0 | 0 |
| `PAMName` | -0.0 | 0 |
| `CPUAffinity` | -0.0 | 0 |
| `LogsDirectory` | -0.0 | 0 |
| `StateDirectory` | -0.0 | 0 |
| `SupplementaryGroups` | -0.0 | 0 |
| `RootDirectory` | -0.0 | 0 |
| `StandardInputData` | -0.0 | 0 |
| `Personality` | -0.0 | 0 |
| `TTYColumns` | -0.0 | 0 |
| `RootHashSignature` | -0.0 | 0 |
| `ReadWritePaths` | -0.0 | 0 |
| `InaccessiblePaths` | -0.0 | 0 |
| `LogNamespace` | -0.0 | 0 |
| `ExtensionImages` | -0.0 | 0 |
| `ReadOnlyPaths` | -0.0 | 0 |
| `NoExecPaths` | -0.0 | 0 |
| `UtmpIdentifier` | -0.0 | 0 |
| `TTYRows` | -0.0 | 0 |
| `RestrictFilesystems` | -0.0 | 0 |
| `SetLoginEnvironment` | -0.0 | 0 |
| `EnvironmentFiles` | -0.0 | 0 |
| `NUMAPolicy` | -0.0 | 0 |
| `SyslogIdentifier` | -0.0 | 0 |
| `LoadCredential` | -0.0 | 0 |
| `BindPaths` | -0.0 | 0 |
| `TTYReset` | -0.1 | 0 |
| `UserNamespacePath` | -0.1 | 0 |
| `TTYVHangup` | -0.1 | 0 |
| `LogExtraFields` | -0.1 | 0 |
| `StandardErrorFileDescriptorName` | -0.1 | 0 |
| `SELinuxContext` | -0.1 | 0 |
| `ExtensionDirectories` | -0.2 | 0 |
