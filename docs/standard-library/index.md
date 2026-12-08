---
tags:
    - Standard Library
---

# Standard Library

The Topaz 2026.1 standard library includes built-in `Core` modules, global utilities, and separately loaded packages. Import the names you need, for example `use Core.Math(PI, Sin)`. Console functions such as `PrintLine` are available without a `use` declaration.

| Area | Start here |
|---|---|
| Math and numerical types | [Math functions](core-library/math/functions.md), [constants](core-library/math/constants.md), [bytes and decimal arithmetic](core-library/types.md), and [GPU computing](core-library/gpu.md) |
| Text and patterns | [Text operations](core-library/text.md), [regular expressions](core-library/regular-expressions/index.md), and [localization](core-library/localization.md) |
| Data and persistence | [JSON](core-library/json.md), [CSV](core-library/csv.md), [date and time](core-library/date-time.md), and [settings storage](core-library/storage.md) |
| Input, output, and collections | [Console I/O](core-library/standard-input-and-output/stdin-and-stdout.md), [files](core-library/standard-input-and-output/files.md), [streams](core-library/streams/index.md), and [collection processing](core-library/streams/sequences.md) |
| Host integration | [Operating-system services](core-library/operating-system-services/index.md) and [processes and system information](core-library/operating-system-services/processes.md) |
| Desktop interfaces | [Graphical user interface](core-library/graphical-user-interface/index.md) and [native dialogs](core-library/graphical-user-interface/dialogs.md) |
| Networking and encoding | [HTTP client](core-library/networking-and-interprocess-communication/socket.md), [HTTP server](core-library/networking-and-interprocess-communication/http-server.md), [TLS](core-library/networking-and-interprocess-communication/ssl.md), and [Base64](core-library/networking-and-interprocess-communication/base64.md) |
| Randomness and cryptography | [Random generators and hashes](core-library/random-and-crypto.md) |
| Diagnostics and developer tools | [Assertions, logs, and reflection](core-library/diagnostics.md) and [source analysis and LSP](core-library/language-tools.md) |
| Native integration | [Extending and embedding](extending-and-embedding.md) |

## Preinstalled packages

The [Preinstalled Packages](preinstalled-packages/index.md) reference explains how to import the packages shipped with Topaz and which platforms their native bindings target.

| Task | Packages |
|---|---|
| Build a desktop interface | [Crystal](preinstalled-packages/crystal.md) |
| Manage settings, events, logs, and translations | [AppKit](preinstalled-packages/appkit.md) |
| Call C library functions | [StdC](preinstalled-packages/stdc.md) |
| Use POSIX or Linux-specific APIs | [Unix](preinstalled-packages/unix.md) and [Linux](preinstalled-packages/linux.md) |
| Call platform frameworks or native APIs | [Windows](preinstalled-packages/windows.md), [Apple](preinstalled-packages/apple.md), and [ObjC](preinstalled-packages/objc.md) |

## Core library compatibility

This table describes implementations in the source tree, not minimum operating-system versions or a certification matrix. Check the linked API pages for runtime dependencies and platform-specific behavior.

:::compatibility
{
"Windows": [
{"feature": "Math and regular expressions", "support": "full"},
{"feature": "Standard I/O and streams", "support": "full"},
{"feature": "OS integration", "support": "partial", "version": "Platform-dependent"},
{"feature": "Desktop GUI", "support": "partial", "version": "Win32"},
{"feature": "HTTP networking", "support": "full"}
],
"macOS": [
{"feature": "Math and regular expressions", "support": "full"},
{"feature": "Standard I/O and streams", "support": "full"},
{"feature": "OS integration", "support": "partial", "version": "Platform-dependent"},
{"feature": "Desktop GUI", "support": "partial", "version": "Cocoa"},
{"feature": "HTTP networking", "support": "full"}
],
"Linux": [
{"feature": "Math and regular expressions", "support": "full"},
{"feature": "Standard I/O and streams", "support": "full"},
{"feature": "OS integration", "support": "partial", "version": "Platform-dependent"},
{"feature": "Desktop GUI", "support": "partial", "version": "GTK 3"},
{"feature": "HTTP networking", "support": "full"}
]
}
:::