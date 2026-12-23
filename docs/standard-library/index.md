---
description: The modules built into the interpreter and the packages that come with it.
icon: material/bookshelf
tags:
    - Standard Library
---

# Standard Library

The standard library has two parts. **Built-in APIs** come with the interpreter. Import a `Core` module with a declaration such as `use Core.Math(PI, Sin)`, or call global utilities such as `PrintLine` without an import. **[Preinstalled packages](preinstalled-packages/index.md)** ship alongside the interpreter and are imported separately, for example `use Crystal.Toasts(Toast)`.

See [Core Modules](core-library/index.md) for the complete alphabetical list of built-in modules.

## Browse built-in APIs by task

| Sidebar section | Start here |
|---|---|
| Data and collections | [Arrays and lazy sequences](core-library/data-and-collections/sequences.md), [JSON](core-library/data-and-collections/json.md), [CSV](core-library/data-and-collections/csv.md), [date and time](core-library/data-and-collections/date-time.md), and [settings storage](core-library/data-and-collections/storage.md) |
| Text and encoding | [Text operations](core-library/text-and-encoding/text.md), [regular expressions](core-library/text-and-encoding/regular-expressions/index.md), [localization](core-library/text-and-encoding/localization.md), and [text encodings and escaping](core-library/text-and-encoding/base64-and-hex.md) |
| Files, streams, and console | [Console I/O](core-library/files-streams-and-console/console.md), [files and directories](core-library/files-streams-and-console/files.md), [streams](core-library/files-streams-and-console/streams.md), and [terminal interfaces](core-library/files-streams-and-console/terminal.md) |
| Math and computing | [Math functions](core-library/math-and-computing/math-functions.md), [constants](core-library/math-and-computing/math-constants.md), [bytes and decimal arithmetic](core-library/math-and-computing/bytes-and-decimal.md), and [GPU computing](core-library/math-and-computing/gpu.md) |
| Networking and security | [HTTP client](core-library/networking-and-security/http-client.md), [HTTP server](core-library/networking-and-security/http-server.md), [TLS](core-library/networking-and-security/tls.md), and [random generators and hashes](core-library/networking-and-security/random-and-crypto.md) |
| Desktop GUI | [Application and window setup](core-library/graphical-user-interface/index.md), [native dialogs](core-library/graphical-user-interface/dialogs.md), and [tray icons](core-library/graphical-user-interface/tray-icons.md) |
| Operating system and native integration | [Operating-system services](core-library/operating-system-services/index.md), [processes and system information](core-library/operating-system-services/processes.md), and [extending and embedding](../language-reference/extending-and-embedding.md) |
| Diagnostics and development tools | [Assertions, logs, and reflection](core-library/diagnostics-and-development-tools/diagnostics.md) and [source analysis and LSP](core-library/diagnostics-and-development-tools/language-tools.md) |

## Reference by type and member

Use the module pages to look up a type or component independently of a tutorial. Entries distinguish constructors, properties, and methods, and describe return values, invalid inputs, and ownership where those details affect a call.

| Module | Types and features |
|---|---|
| `Core.Json` | [`Document`](core-library/data-and-collections/json.md#document-component), [`Node`](core-library/data-and-collections/json.md#node-component), and [`JsonKind`](core-library/data-and-collections/json.md#nodekind-jsonkind) |
| `Core.Streams` | [`MemoryStream`](core-library/files-streams-and-console/streams.md#memorystream-component), [`FileStream`](core-library/files-streams-and-console/streams.md#filestream-component), [`TextReader`](core-library/files-streams-and-console/streams.md#textreader-component), and [`TextWriter`](core-library/files-streams-and-console/streams.md#textwriter-component) |
| `Core.Csv` | [`Dialect`](core-library/data-and-collections/csv.md#dialect-component), [`Reader`](core-library/data-and-collections/csv.md#reader-component), [`Row`](core-library/data-and-collections/csv.md#row-component), and [`Writer`](core-library/data-and-collections/csv.md#writer-component) |
| `Core.DateTime` | [`Date`](core-library/data-and-collections/date-time.md#date-value-type), [`Time` and `DateTime`](core-library/data-and-collections/date-time.md#time-and-datetime-value-types), and [`Instant` and `Duration`](core-library/data-and-collections/date-time.md#instant-and-duration-value-types) |
| `Core.GPU` | [Vector and matrix types](core-library/math-and-computing/gpu.md#vector-and-matrix-types), [math functions](core-library/math-and-computing/gpu.md#coregpu-functions), and [`GlobalThreadIndex()`](core-library/math-and-computing/gpu.md#globalthreadindex-integer) |
| `Core.GUI` | [Windows](core-library/graphical-user-interface/window.md), [built-in controls](core-library/graphical-user-interface/system-components.md), and [`TrayIcon`](core-library/graphical-user-interface/tray-icons.md#trayicon-reference) |

## Preinstalled packages

The [Preinstalled Packages](preinstalled-packages/index.md) reference explains how to import the packages shipped with Topaz and which platforms their native bindings target.

| Task | Packages |
|---|---|
| Build a desktop interface | [Crystal](preinstalled-packages/crystal/index.md), [shared design features](preinstalled-packages/crystal/design.md), and [toast notifications](preinstalled-packages/crystal/toasts.md) |
| Build an interactive terminal interface | [`Core.TUI`](core-library/files-streams-and-console/terminal.md) |
| Manage settings, events, logs, and translations | [AppKit](preinstalled-packages/appkit.md) |
| Build and test a local REST API | [REST](preinstalled-packages/rest.md) |
| Call C library functions | [StdC](preinstalled-packages/native-bindings/stdc/index.md) |
| Use POSIX or Linux-specific APIs | [Unix](preinstalled-packages/native-bindings/unix.md) and [Linux](preinstalled-packages/native-bindings/linux.md) |
| Call platform frameworks or native APIs | [Windows](preinstalled-packages/native-bindings/windows.md), [Apple](preinstalled-packages/native-bindings/apple.md), and [ObjC](preinstalled-packages/native-bindings/objc.md) |

## Core library compatibility

This table summarizes the important backends in the current source tree. It is not a minimum-OS or device certification matrix. Use the linked API pages for runtime prerequisites, tested behavior, and feature-specific limitations. A module import alone does not confirm that an optional native library, driver, or graphical session is available.

:::compatibility
{
  "Windows": [
    {"feature": "Math and regular expressions", "support": "full"},
    {"feature": "Standard I/O and streams", "support": "full"},
    {"feature": "OS integration", "support": "full", "version": "Win32 shell and theme APIs"},
    {"feature": "Desktop GUI", "support": "full", "version": "Win32"},
    {"feature": "Dialogs", "support": "full", "version": "Native Windows dialogs"},
    {"feature": "GPU kernels", "support": "full", "version": "Direct3D 12. 64-bit integers need device and compiler support"},
    {"feature": "HTTP networking", "support": "full", "version": "HTTP server listens on IPv4 loopback"},
    {"feature": "HTTPS/TLS", "support": "full", "version": "Schannel"},
    {"feature": "PKCS #12 server credentials", "support": "full", "version": ".pfx and .p12 files"},
    {"feature": "Terminal UI", "support": "full", "version": "Windows console"},
    {"feature": "Processes and system information", "support": "full"},
    {"feature": "Portable assembly", "support": "full", "version": "Runs everywhere. Direct machine code on x86-64 and ARM64"}
  ],
  "macOS": [
    {"feature": "Math and regular expressions", "support": "full"},
    {"feature": "Standard I/O and streams", "support": "full"},
    {"feature": "OS integration", "support": "partial", "version": "OpenPath, Reveal, and IsDarkMode return false"},
    {"feature": "Desktop GUI", "support": "full", "version": "Cocoa"},
    {"feature": "Dialogs", "support": "full", "version": "Native Cocoa dialogs"},
    {"feature": "GPU kernels", "support": "partial", "version": "Metal. Kernels that use Double values are not supported"},
    {"feature": "HTTP networking", "support": "full", "version": "HTTP server listens on IPv4 loopback"},
    {"feature": "HTTPS/TLS", "support": "full", "version": "OpenSSL runtime required"},
    {"feature": "PKCS #12 server credentials", "support": "no", "version": "Not available"},
    {"feature": "Terminal UI", "support": "full", "version": "POSIX terminal"},
    {"feature": "Processes and system information", "support": "full"},
    {"feature": "Portable assembly", "support": "full", "version": "Runs everywhere. Direct machine code on x86-64 and ARM64"}
  ],
  "Linux": [
    {"feature": "Math and regular expressions", "support": "full"},
    {"feature": "Standard I/O and streams", "support": "full"},
    {"feature": "OS integration", "support": "partial", "version": "OpenPath, Reveal, and IsDarkMode return false"},
    {"feature": "Desktop GUI", "support": "full", "version": "GTK 3. Needs the GTK runtime and a graphical session"},
    {"feature": "Dialogs", "support": "partial", "version": "GTK 3 dialogs. Print and Authenticate are not supported"},
    {"feature": "GPU kernels", "support": "full", "version": "Vulkan, OpenCL, or CPU fallback. Device and compiler capabilities apply"},
    {"feature": "HTTP networking", "support": "full", "version": "HTTP server listens on IPv4 loopback"},
    {"feature": "HTTPS/TLS", "support": "full", "version": "OpenSSL runtime required"},
    {"feature": "PKCS #12 server credentials", "support": "no", "version": "Not available"},
    {"feature": "Terminal UI", "support": "full", "version": "POSIX terminal"},
    {"feature": "Processes and system information", "support": "full"},
    {"feature": "Portable assembly", "support": "full", "version": "Runs everywhere. Direct machine code on x86-64 and ARM64"}
  ]
}
:::

The CPU JIT backends and their architecture names are listed under [runtime compatibility](../language-reference/runtime/optimization.md#cpu-targets). API availability and native compilation support are separate: an API can be usable even when a particular JIT or GPU backend is not.