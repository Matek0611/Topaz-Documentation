---
description: Core is the namespace for modules registered by the Topaz interpreter.
icon: material/library
tags:
    - Standard Library
    - Core Library
---

# Core Modules

`Core` is the namespace for modules registered by the Topaz interpreter. You can import individual names with `use Core.Module(Member)`. You do not need to install a package to use these modules. Global language utilities such as `PrintLine` and the `System` object are not separate `Core` modules.

```topaz
use Core.Text(Upper);
use Core.Math(PI);

PrintLine(Upper('topaz'));
PrintLine(PI);
```

Use `use Core.Text(*)` to import all exported names, or `use Core.Text(Upper as Uppercase)` to give one a local alias. Import only the members needed to make dependencies and naming conflicts easier to see. See [Source Files](../../language-reference/lexical-structure/source-files.md#packages-and-modules) for module and package imports.

The table lists the modules registered by the current interpreter source. A module being present does not guarantee that its backend is available on every host. The module reference pages document their public types, constructors, methods, properties, arguments, return values, and relevant error behavior. See the linked pages for requirements and compatibility.

| Module | What to use it for |
|---|---|
| [`Core.Collections`](#corecollections) | Registered namespace with no public members in the current implementation. |
| [`Core.Crypto`](networking-and-security/random-and-crypto.md#random-data-and-digest-functions) | Generate secure random bytes, compute digests and HMACs, or generate UUIDs. |
| [`Core.Csv`](data-and-collections/csv.md) | Read and write tabular text using dialects, rows, readers, and writers. |
| [`Core.DateTime`](data-and-collections/date-time.md) | Work with civil dates and times, instants, and durations. |
| [`Core.Diagnostics`](diagnostics-and-development-tools/diagnostics.md#assertion-functions) | Check invariants with assertions. |
| [`Core.Dialogs`](graphical-user-interface/dialogs.md) | Show native messages, confirmations, and pickers. |
| [`Core.Encoding`](text-and-encoding/base64-and-hex.md) | Convert UTF-8 text to and from Base64 or hex, encode URL values, and escape HTML text. |
| [`Core.GPU`](math-and-computing/gpu.md) | Use vector and matrix types and write compute kernels. |
| [`Core.GUI`](graphical-user-interface/index.md) | Create desktop applications, windows, controls, and tray icons. |
| [`Core.HTTP`](networking-and-security/http-server.md) | Receive HTTP or HTTPS requests on an IPv4 loopback listener. |
| [`Core.IO`](files-streams-and-console/files.md) | Read and write text files, manage directories, and work with paths. |
| [`Core.Json`](data-and-collections/json.md) | Parse, inspect, build, and format JSON documents. |
| [`Core.Language`](diagnostics-and-development-tools/language-tools.md) | Analyze Topaz source for diagnostics, formatting, navigation, and editor features. |
| [`Core.Localization`](text-and-encoding/localization.md) | Load translation catalogs, resolve plural forms, and check placeholders. |
| [`Core.Logging`](diagnostics-and-development-tools/diagnostics.md#capture-application-logs) | Filter, format, and route structured log records. |
| [`Core.Lsp`](diagnostics-and-development-tools/language-tools.md#work-with-language-server-protocol-messages) | Exchange Language Server Protocol messages over framed JSON-RPC connections. |
| [`Core.Math`](math-and-computing/math-functions.md) | Use numeric functions and [mathematical constants](math-and-computing/math-constants.md). |
| [`Core.Media`](graphical-user-interface/media.md) | Play audio and video files. |
| [`Core.Net`](networking-and-security/http-client.md) | Send HTTP and HTTPS requests or download response bodies to files. |
| [`Core.OS`](operating-system-services/index.md) | Inspect the host environment, launch processes, and perform supported shell operations. |
| [`Core.Random`](networking-and-security/random-and-crypto.md#generator-methods) | Generate repeatable pseudorandom sequences from a seed. |
| [`Core.Reflection`](diagnostics-and-development-tools/diagnostics.md#inspect-declarations-and-values) | Inspect types, attributes, component members, and module exports. |
| [`Core.Regex`](text-and-encoding/regular-expressions/index.md) | Match, find, split, and replace text with regular expressions. |
| [`Core.Storage`](data-and-collections/storage.md) | Store application settings by key. |
| [`Core.Streams`](files-streams-and-console/streams.md) | Read and write binary or text streams, or build [lazy sequences](data-and-collections/sequences.md). |
| [`Core.Text`](text-and-encoding/text.md) | Search, trim, split, and combine strings. |
| [`Core.TUI`](files-streams-and-console/terminal.md) | Draw buffered terminal interfaces and receive keyboard, mouse, and resize events. |
| [`Core.Types`](math-and-computing/bytes-and-decimal.md) | Use byte buffers and decimal values with explicit precision and scale. |

## Core.Collections

The interpreter creates `Core.Collections` but does not register public types, constants, or functions in it. Use the built-in [arrays](../../language-reference/inbuilt-types/arrays.md) and [maps](../../language-reference/inbuilt-types/maps.md) for materialized collections. Use the [sequence functions in `Core.Streams`](data-and-collections/sequences.md) when you need to generate or transform values lazily.

## Common distinctions

- **`Core.Net` and `Core.HTTP`:** The former sends requests. The latter handles inbound requests on a loopback listener. Both use the interpreter's [TLS backend](networking-and-security/tls.md) for HTTPS.
- **`Core.IO` and `Core.Streams`:** `ReadText()` reads a whole text file. `FileStream` supports incremental reads, writes, and seeking.
- **`Core.Language` and `Core.Lsp`:** The former analyzes source text. The latter handles the protocol used to exchange results with an editor or another process.
