---
tags:
    - Standard Library
---

# Preinstalled Packages

Preinstalled packages are source modules shipped alongside the interpreter rather than built-in `Core` modules. They are not imported automatically. If the interpreter cannot locate them, pass the directory that contains the package folders with `-p`. For example, from the interpreter source checkout:

```text
topaz -p release/packages script.tpz
```

Import names with `use Package.Module(Name)`. This example imports the application event helpers without depending on a platform binding:

```topaz
use AppKit.Events(SubscriberCount);

PrintLine(SubscriberCount('viewer.refresh'));
```

With no subscriptions, the result is `0`.

| Package | Modules and purpose |
|---|---|
| [Crystal](crystal.md) | Desktop controls, views, editing, docking, ribbons, and themes built on `Core.GUI`. |
| [AppKit](appkit.md) | Application events, localization, logging, and settings written in Topaz. |
| [StdC](stdc.md) | Native C types and bindings for memory, strings, time, math, and standard I/O. |
| [Unix](unix.md) | POSIX files, directories, processes, signals, threads, memory mapping, and sockets. |
| [Linux](linux.md) | Linux-specific epoll, eventfd, timerfd, and inotify interfaces. |
| [Windows](windows.md) | Win32 bindings and wrappers for windows, files, timing, registry, shell, and Winsock. |
| [Apple](apple.md) | macOS bindings for CoreFoundation, CoreGraphics, Dispatch, Security, and libSystem. |
| [ObjC](objc.md) | Objective-C runtime and message dispatch bindings on macOS. |

## Platform compatibility

The table summarizes the native bindings. For Crystal, see the [desktop backend requirements](../core-library/graphical-user-interface/index.md).

:::compatibility
{
  "Windows": [
    {"feature": "Windows bindings", "support": "partial", "version": "Partly tested on x64"},
    {"feature": "C library bindings", "support": "partial", "version": "StdC tested on x64"}
  ],
  "macOS": [
    {"feature": "Apple and ObjC bindings", "support": "partial", "version": "Source available"},
    {"feature": "C and POSIX bindings", "support": "partial", "version": "StdC and Unix source"}
  ],
  "Linux": [
    {"feature": "Linux kernel bindings", "support": "partial", "version": "Source available"},
    {"feature": "C and POSIX bindings", "support": "partial", "version": "StdC and Unix source"}
  ]
}
:::

The bundled package notes distinguish source availability from runtime testing. Apple, ObjC, Unix, and Linux bindings are listed as parse-only. A successful import does not guarantee a particular native symbol is available when called. Check the target system and use the package's type aliases instead of guessing native layouts. See [Extending and embedding](../extending-and-embedding.md) for native-call conventions.
