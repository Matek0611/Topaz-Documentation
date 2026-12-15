---
tags:
    - Standard Library
    - Native Bindings
---

# StdC.Types

C-compatible type aliases and structures for native declarations. This is the only StdC module that also works on 32-bit targets.

```topaz
use StdC.Types(...);
```

Works on 32-bit and 64-bit targets.

The signatures below are copied from the package source. See [StdC](index.md) for conventions that apply to every module.

## Scalar aliases

| Alias | Topaz type | Notes |
|---|---|---|
| `CBool` | `Boolean` | |
| `CInt8`, `CUInt8` | `TinyInteger`, `TinyNatural` | `CChar` and `CUChar` are aliases |
| `CInt16`, `CUInt16` | `SmallInteger`, `SmallNatural` | `CShort`, `CUShort` |
| `CInt32`, `CUInt32` | `Integer`, `Natural` | `CInt`, `CUInt`, `CSigned`, `CUnsigned` |
| `CInt64`, `CUInt64` | `LongInteger`, `LongNatural` | `CLongLong`, `CULongLong` |
| `CLong`, `CULong` | 32-bit on Windows, 64-bit on 64-bit Linux and macOS | The C `long` differs between systems. Use these instead of guessing. |
| `CFloat`, `CDouble` | `Single`, `Double` | |
| `CSize`, `CPtrDiff` | `LongNatural`, `LongInteger` on 64-bit targets | |
| `int8_t` ... `uint64_t` | The fixed-width integers | |
| `size_t`, `ssize_t`, `ptrdiff_t`, `intptr_t`, `uintptr_t` | Pointer-sized integers | |
| `time_t` | `CInt64` | |
| `clock_t` | `CLong` | |
| `wchar_t` | `SmallNatural` on Windows, `Integer` elsewhere | |
| `FILE` | `Pointer` | An open C stream |
| `fpos_t` | `LongInteger` | |

## Records

### `tm`

Broken-down calendar time, used by [`StdC.Time`](time.md).

```text
tm_sec, tm_min, tm_hour, tm_mday, tm_mon, tm_year, tm_wday, tm_yday, tm_isdst: CInt
tm_gmtoff: CLong      (Linux and macOS only)
tm_zone: Pointer      (Linux and macOS only)
```

### `timespec`

```text
tv_sec: time_t
tv_nsec: CLong
```

## Why use these names

C type widths depend on the platform. Declaring a native signature with `CLong` instead of `Integer` or `LongInteger` keeps the same source correct on Windows and on Linux or macOS.
