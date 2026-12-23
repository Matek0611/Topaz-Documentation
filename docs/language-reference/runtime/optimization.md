---
description: The interpreter accepts a bytecode optimization level from 0 to 4.
icon: material/speedometer
tags:
    - Language Reference
    - Runtime
---

# Optimization Levels

The interpreter accepts a bytecode optimization level from `0` to `4`. Set it on the command line:

```sh
topaz --optimization-level=0 program.tpz
topaz --optimization-level=2 program.tpz
```

The short option is `-O`. The level is its argument. If no level is supplied, the VM defaults to `1`.

| Level | Current implementation |
|---|---|
| `0` | Disables the bytecode optimizer and automatic function and loop JIT. Useful for comparing behavior with the optimized path. |
| `1` | Default. Enables bytecode cleanup and eligibility checks for automatic function and loop JIT. Eligible code can still run as bytecode. |
| `2` | Includes level `1` behavior and additional bytecode cleanup, including removal of eligible redundant register moves. |
| `3` | Accepted. The current bytecode optimizer has no additional level-3-specific pass. |
| `4` | Accepted. The current bytecode optimizer has no additional level-4-specific pass. |

Levels are not promises of a particular speedup or native compilation. Optimization is an implementation detail and may change between interpreter versions. The interactive debugger limits its run VM to level `2` when a higher level was requested.

## Automatic and explicit native compilation

Automatic JIT compilation is considered at level `1` or above for supported functions and loops. Unsupported operations and runtime conditions can keep execution on the bytecode path. Explicit `@Native` is a separate request and can still be considered at level `0`. It may also fall back to bytecode.

Set `TOPAZ_NO_AUTOJIT` to a nonempty value before starting the process to disable the automatic JIT while retaining bytecode optimization. It does not disable explicit `@Native`. Unset it to restore the normal behavior.

When diagnosing a suspected optimization issue, run the same input at levels `0` and `1`, and compare output and errors. Keep the interpreter version, architecture, and environment the same. Level `0` is a diagnostic comparison, not a way to undo side effects.

## Assembly code

[Portable Assembly](../assembly/index.md) has its own path: eligible `@Assembly` functions are translated straight to machine code, and other blocks are lowered to Topaz code that follows the rules above. See [Assembly performance](../assembly/performance.md).

## CPU targets

| Running interpreter architecture | Native CPU backend |
|---|---|
| x64 | x86-64 machine code |
| arm64 | AArch64 machine code |

Availability depends on the interpreter build and the code being compiled. `Core.OS.Arch()` identifies the running interpreter architecture, which can differ from the physical CPU under emulation. See [How Topaz Works](../how-topaz-works.md) for execution paths and the `TOPAZ_NATIVE` preprocessor symbol.
