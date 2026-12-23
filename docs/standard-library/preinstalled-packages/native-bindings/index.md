---
description: The native-binding packages let Topaz code call operating-system and C library functions directly, without writing a native extension.
icon: material/power-plug-outline
tags:
    - Standard Library
    - Preinstalled Packages
    - Native Bindings
---

# Native Bindings

The native-binding packages let Topaz code call operating-system and C library functions directly, without writing a native extension. They are ordinary Topaz modules whose functions are declared with `@External`, so you import them like any other module.

```topaz
use StdC.Math(sqrt);

PrintLine(sqrt(2.0) > 1.4);
```

```text
true
```

Run scripts that use them with the package folder on the path:

```powershell
topaz -p packages script.tpz
```

Each package page lists the declarations of its modules. Their names and behavior follow the documentation of the operating system.

## Choose a package

| Package | Binds | Use it for | Test status |
|---|---|---|---|
| [StdC](stdc/index.md) | The C standard library | Math, memory, C strings, `stdio`, `time` | Tested on Windows x64 |
| [Windows](windows.md) | Kernel32, User32, Gdi32, Advapi32, Shell32, Ws2_32 | Win32 calls and structures | Partly tested on Windows x64 |
| [Unix](unix.md) | POSIX | File descriptors, signals, sockets, threads | Parses only, never run |
| [Linux](linux.md) | `epoll`, `eventfd`, `timerfd`, `inotify` | Linux kernel facilities | Parses only, never run |
| [Apple](apple.md) | CoreFoundation, CoreGraphics, Dispatch, Security, `libSystem` | macOS system frameworks | Parses only, never run |
| [ObjC](objc.md) | The Objective-C runtime and message sends | Objective-C classes and objects | Parses only, never run |

"Parses only" means the declarations load, but no program has called them. Treat those packages as a starting point and test each call on the target system.

`Windows`, `Unix` and `Apple` use helpers from `StdC`, so keep it available too.

## Conventions shared by every package

- **Names are kept.** An imported function or constant has the name it has in the C header or the operating-system documentation.
- **Resolution is lazy.** The library and the symbol are resolved on the first call. Importing a module does not prove that every function exists on the machine.
- **Each package has a `Types` module** with the C type names, handle types and structures.
- **Structures are records.** Declare a variable and pass it with `ref`:

    ```topaz
    use Windows.Types(SYSTEMTIME);
    use Windows.Kernel32(GetSystemTime);

    var Now: SYSTEMTIME;
    GetSystemTime(ref Now);
    PrintLine(Now.wYear >= 2026);
    ```

    ```text
    true
    ```

- **Size fields are filled for you.** Fields such as `dwLength`, `cb` or `cbSize` are set by the structure's constructor.
- **Copy and share rules.** Assigning a structure or passing it by value copies it. A `ref` parameter shares it. Records with a destructor are still shared, and storing a record in an array or a map does not copy it.
- **Fixed array fields are views.** `Data.cFileName[0]` reads and writes in place. The array taken from a field cannot be resized.
- **Optional pointers.** Where an optional or opaque structure is typed `Pointer`, pass `nil` or a block from `StdC.Memory.Alloc`.

## Safety

Native calls skip Topaz's checks. A wrong signature, a wrong structure layout, a freed pointer or a buffer that is too small can crash the process or corrupt memory, and Topaz cannot always report it as an exception.

- Match the declaration to the documented C signature, including integer widths. Prefer the `C*` aliases from `StdC.Types`.
- Release what you allocate, with the deallocator the API names.
- Do not keep a native pointer longer than the API allows.
- Prefer the portable [Core library](../../core-library/index.md) when it already offers the feature.

## See also

- [Extending and embedding](../../../language-reference/extending-and-embedding.md)
- [Preinstalled packages](../index.md)
