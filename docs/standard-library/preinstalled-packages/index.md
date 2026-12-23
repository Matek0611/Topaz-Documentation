---
description: Preinstalled packages are source modules shipped alongside the interpreter rather than built-in Core modules.
icon: material/package-variant-closed
tags:
    - Standard Library
---

# Preinstalled Packages

Preinstalled packages are source modules shipped alongside the interpreter rather than built-in `Core` modules. They are not imported automatically. If the interpreter cannot locate them, pass the directory that contains the package folders with `-p`. For example, from the Topaz folder:

```text
topaz -p packages script.tpz
```

Import names with `use Package.Module(Name)`. This example imports the application event helpers without depending on a platform binding:

```topaz
use AppKit.Events(SubscriberCount);

PrintLine(SubscriberCount('viewer.refresh'));
```

With no subscriptions, the result is `0`.

The preinstalled packages are versioned together with the interpreter, so the packages of release 2026.1 report version `2026.1`. Check yours with [`topaz -m tpm list`](../../tools/packages/tpm.md).

Terminal drawing and input are provided by the built-in [`Core.TUI`](../core-library/files-streams-and-console/terminal.md) module.

## Application and desktop libraries

| Package | Modules and purpose |
|---|---|
| [Crystal](crystal/index.md) | Desktop controls, views, editing, docking, ribbons, and themes built on `Core.GUI`. See also [shared design features](crystal/design.md) and [toast notifications](crystal/toasts.md). |
| [AppKit](appkit.md) | Application events, localization, logging, and settings written in Topaz. |
| [REST](rest.md) | Attribute-routed HTTP and HTTPS APIs, JSON responses, and socketless request tests. |
| [UnitTest](unittest/index.md) | Unit tests with attribute fixtures, fluent assertions, spies, stubs, mocks, and TAP, JSON, and JUnit reports. |

## Native bindings

| Package | Modules and purpose |
|---|---|
| [StdC](native-bindings/stdc/index.md) | Native C types and bindings for memory, strings, time, math, and standard I/O. |
| [Unix](native-bindings/unix.md) | POSIX files, directories, processes, signals, threads, memory mapping, and sockets. |
| [Linux](native-bindings/linux.md) | Linux-specific epoll, eventfd, timerfd, and inotify interfaces. |
| [Windows](native-bindings/windows.md) | Win32 bindings and wrappers for windows, files, timing, registry, shell, and Winsock. |
| [Apple](native-bindings/apple.md) | macOS bindings for CoreFoundation, CoreGraphics, Dispatch, Security, and libSystem. |
| [ObjC](native-bindings/objc.md) | Objective-C runtime and message dispatch bindings on macOS. |

## Platform compatibility

The table summarizes the native bindings. For Crystal, see the [desktop backend requirements](../core-library/graphical-user-interface/index.md).

:::compatibility
{
  "Windows": [
    {"feature": "Windows bindings", "support": "partial", "version": "Partly tested on x64"},
    {"feature": "C library bindings", "support": "full", "version": "StdC, tested on x64"}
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

The bundled package notes distinguish source availability from runtime testing. Apple, ObjC, Unix, and Linux bindings are listed as parse-only. A successful import does not guarantee a particular native symbol is available when called. Check the target system and use the package's type aliases instead of guessing native layouts. See [Extending and embedding](../../language-reference/extending-and-embedding.md#call-a-native-library) for native-call conventions.
