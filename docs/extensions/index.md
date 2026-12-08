---
title: Extensions
tags:
    - Development
---

# Extensions

Topaz has editor integrations for Visual Studio Code and IntelliJ IDEA. Both recognize Topaz source (`.tpz`) and package manifest (`.tpk`) files. You can install either integration without changing how you run scripts from a terminal.

| Editor | Setup guide | Editor requirement |
|---|---|---|
| Visual Studio Code | [Topaz for Visual Studio Code](vscode/index.md) | VS Code 1.90 or later in the 1.x series |
| IntelliJ IDEA | [Topaz for IntelliJ IDEA](intellij-idea/index.md) | IntelliJ IDEA 2025.3 or later. Language server features also require the IDE's built-in LSP client. |

## What you need

| To do this | Set up |
|---|---|
| Edit Topaz files with highlighting and snippets or templates | Install the editor integration. Neither executable is required. |
| Run a script or open the interactive console | Install the `topaz` interpreter and configure the integration to find it. |
| Get diagnostics while typing, completion, and navigation | Install `topaz-lsp` and enable the language server in your editor. |
| Import packages such as Crystal or AppKit | Point the integration at the directory containing the package folders if it cannot locate them automatically. |

The interpreter and language server are separate executables. For example, if script execution works but completion is missing, check `topaz-lsp` rather than reinstalling the interpreter. Neither integration includes a debugger.

## Build the toolchain from source

If you already have the required executables, skip this step. To build them, install Lazarus with Free Pascal and run the following from the Topaz Interpreter repository root:

```sh
lazbuild interpreter/tpzx/topazx.lpi --bm=Release
lazbuild interpreter/tpzlsp/topazlsp.lpi --bm=Release
```

Look for `topaz` and `topaz-lsp` in `release/bin`. On Windows the executable names end in `.exe`. In a source checkout, the package directory is `release/packages`. See [Preinstalled Packages](../standard-library/preinstalled-packages/index.md) for what it contains.
