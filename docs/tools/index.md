---
icon: material/tools
status: new
description: Command-line interpreter, terminal IDE, packages, localization, and language server.
tags:
    - Tools
---

# Tools

Topaz ships as a small set of programs and file formats. This section documents how to operate them, as opposed to the language itself.

<div class="grid cards" markdown>

-   :material-console-line: __[Command-line interpreter](command-line.md)__

    Run scripts and inline code, use the interactive session, and choose the options for packages, optimization, diagnostics, and language.

-   :material-application-edit-outline: __[Terminal IDE](terminal-ide.md)__

    Edit, run, and debug in a text-mode IDE with tabs, a messages panel, and a bytecode debugger.

-   :material-package-variant: __[Packages](packages/index.md)__

    How `use Package.Module(...)` is resolved, how to create a package, and the `package.tpk` [manifest reference](packages/manifest.md).

-   :material-translate: __[Localization](localization.md)__

    Switch the language of interpreter messages and write a new translation.

-   :material-server-network-outline: __[Language server](language-server.md)__

    Connect `topaz-lsp` to an editor for diagnostics, completion, and navigation.

</div>

## Programs in a release

| Program | Purpose | Reference |
|---|---|---|
| `topaz` | Interpreter, interactive session, and terminal IDE. | [Command-line interpreter](command-line.md) |
| `topaz-lsp` | Language server for editors. | [Language server](language-server.md) |
| `topazlib` | Shared library that embeds the interpreter in other programs. | [Extending and embedding](../language-reference/extending-and-embedding.md) |

## File types

| Extension | Content |
|---|---|
| `.tpz` | Topaz source: a script or a module. Save as UTF-8 without a byte-order mark. |
| `.tpk` | Package manifest, always named `package.tpk`. See [Manifest reference](packages/manifest.md). |
| `.po`, `.pot` | Translation files and templates. See [Localization](localization.md). |

For editor integrations, see [Extensions](../extensions/index.md).
