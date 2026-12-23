---
icon: material/tools
description: Command-line interpreter, terminal IDE, packages, localization, and language server.
tags:
    - Tools
---

# Tools

Topaz ships as a small set of programs and file formats. This section documents how to operate them, as opposed to the language itself.

## The Topaz folder

An installed Topaz is one folder. Pages in this documentation give paths relative to it.

| Folder | Holds |
|---|---|
| `bin` | The `topaz` interpreter, `topaz-lsp` and the `topazlib` library for [embedding](../language-reference/extending-and-embedding.md). |
| `packages` | The [preinstalled packages](../standard-library/preinstalled-packages/index.md). This is the default packages directory. |
| `tools` | Tools written in Topaz, such as the [Visual IDE](visual-ide/index.md) in `tools/tvide` and [tpm](packages/tpm.md) in `tools/tpm`. |
| `stubs` | Interpreters for other systems, used to [build executables](standalone-executables.md#build-for-another-system). |
| `tests` | Test scripts for the interpreter. Run them with `topaz -m tests`. |
| `lang` | Message translations. |

In the source checkout this folder is called `release`.

You can [run the tools and tests by name](command-line.md#run-programs-and-bundled-tools) from any folder, for example `topaz -m tvide`.

<div class="grid cards" markdown>

-   :material-console-line: __[Command-line interpreter](command-line.md)__

    Run scripts and inline code, use the interactive session, and choose the options for packages, optimization, diagnostics, and language.

-   :material-application-edit-outline: __[Terminal IDE](terminal-ide.md)__

    Edit, run, and debug in a text-mode IDE with tabs, a messages panel, and a bytecode debugger.

-   :material-application-brackets-outline: __[Visual IDE](visual-ide/index.md)__

    Edit code, design windows, and debug in a graphical IDE.

-   :material-package-up: __[Standalone executables](standalone-executables.md)__

    Build a program and its packages into one file.

-   :material-package-variant: __[Packages](packages/index.md)__

    How `use Package.Module(...)` is resolved, how to create a package, package sets, and the `package.tpk` [manifest reference](packages/manifest.md). Install packages and their dependencies with [tpm](packages/tpm.md).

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
| `.tpkg` | Package archive made by [tpm](packages/tpm.md). A zip file with one package folder. |
| `.tpzw` | Window design of the [Visual IDE](visual-ide/window-designer.md). |
| `.tpzproj` | Project settings. See [Project files](standalone-executables.md#project-files). |
| `.po`, `.pot` | Translation files and templates. See [Localization](localization.md). |

For editor integrations, see [Extensions](extensions/index.md).
