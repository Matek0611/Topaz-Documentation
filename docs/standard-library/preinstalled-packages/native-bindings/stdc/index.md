---
description: Call the C standard library from Topaz.
tags:
    - Standard Library
    - Preinstalled Packages
    - Native Bindings
---

# StdC

`StdC` binds the C standard library. Use it when you must match an existing C interface: calling a function that Topaz does not wrap, sharing a struct layout or handling raw memory. When Topaz already has an API for the job, such as [math](../../../core-library/math-and-computing/math-functions.md), [text](../../../core-library/text-and-encoding/text.md) or [streams](../../../core-library/files-streams-and-console/streams.md), prefer it. It is safer.

The package binds `msvcrt.dll` on Windows, `libc.so.6` and `libm.so.6` on Linux, and `libSystem` on macOS. It needs a 64-bit build. Only [`StdC.Types`](types.md) also supports 32-bit.

## Modules

| Module | Header or role | Page |
|---|---|---|
| `StdC.Types` | C type names such as `CInt`, `size_t`, `FILE`, `tm` | [Types](types.md) |
| `StdC.Math` | `math.h`, with `Double` and `Single` (`f`) variants | [Math](math.md) |
| `StdC.Ctype` | `ctype.h` character classes | [Ctype](ctype.md) |
| `StdC.StdLib` | `stdlib.h`: allocation, conversion, `qsort`, `bsearch`, `getenv` | [StdLib](stdlib.md) |
| `StdC.Strings` | `string.h`, plus `Blank` for output buffers | [Strings](strings.md) |
| `StdC.Stdio` | `stdio.h`, including variadic `printf`, `fprintf`, `sprintf` | [Stdio](stdio.md) |
| `StdC.Time` | `time.h` | [Time](time.md) |
| `StdC.Memory` | Topaz helpers: `Alloc`, `Resize`, `Offset`, `AddressOf`, typed reads and writes | [Memory](memory.md) |
| `StdC.Text` | Topaz helpers: `ToPointer`, `FromPointer`, `FromSystemPointer` | [Text](text.md) |

## Getting started

Start the interpreter with the package folder on the package path, then import what you need:

```powershell
topaz -p packages script.tpz
```

```topaz
use StdC.Math(sqrt);

PrintLine(sqrt(81.0));
```

```text
9
```

A function keeps its C name and C spelling, so `sqrt` is lowercase while Topaz's own names are capitalized.

## How the binding works

- Each function is declared with `@External`, which names the library. The library and symbol are looked up on the **first call**, not at import. A successful `use` does not prove that the function exists on the current system.
- Topaz values are converted to the C parameter types in the declaration. Use the aliases from [`StdC.Types`](types.md) (`CInt`, `CLong`, `size_t`) when you write your own declarations, because `long` has a different width on Windows than on Linux and macOS.
- Variadic functions, for example `printf`, are declared with their fixed parameters followed by the values you pass.
- A C structure is a Topaz `record`. Pass it with `ref` so the C function writes into your variable.

## Memory and ownership

Everything here is **unchecked**. Nothing is freed for you.

| You get a pointer from | Release it with |
|---|---|
| `StdC.Memory.Alloc`, `Resize` | `StdC.StdLib.free` |
| `StdC.Text.ToPointer` | `StdC.StdLib.free` |
| `malloc`, `calloc`, `realloc` | `StdC.StdLib.free` |
| A C function that documents ownership | The release function named in that documentation |

A pointer is not a Topaz string. Do not print it or concatenate it. Convert it with `StdC.Text.FromPointer` (UTF-8) or `FromSystemPointer` (the system code page), and free it when you are done.

```topaz
use StdC.Text(ToPointer, FromPointer);
use StdC.StdLib(free);

var Native := ToPointer('zażółć');
PrintLine(FromPointer(Native));
free(Native);
```

```text
zażółć
```

## Text encoding

`CString` is encoded as UTF-8 when passed to C. `String(CString(...))` decodes with the ANSI code page, so use `FromPointer` for UTF-8 data. On Windows, `msvcrt.dll` reads narrow file paths as ANSI, so use the [`Windows`](../windows.md) package for non-ASCII paths.

## Limits

- `long double` is not supported.
- Only a sample of the functions is covered by runtime tests, on Windows x64.
- Always use the matching deallocator. Freeing memory with a different allocator is undefined behavior.

## See also

- [Native bindings](../index.md)
- [Calling native code](../../../../language-reference/extending-and-embedding.md)
