---
description: Use a Topaz editor extension to highlight code, start scripts from the editor, and get feedback as you type.
title: Extensions
tags:
    - Editor Extensions
---

# Extensions

Use a Topaz editor extension to highlight code, start scripts from the editor, and get feedback as you type. Both integrations recognize Topaz source (`.tpz`) and package manifest (`.tpk`) files. You can start with highlighting alone and add the interpreter or language server when you need them.

## Choose your editor

<div class="grid cards" markdown>

-   **Visual Studio Code**

    Requires VS Code 1.90 or later in the 1.x series. Install the `.vsix` for syntax highlighting, snippets, and a basic outline. Use Topaz tasks to save repeatable runs and see reported errors in **Problems**.

    [Set up VS Code :material-arrow-right:](vscode.md)

-   **IntelliJ IDEA**

    Requires IntelliJ IDEA 2025.3 or later. Install the plugin `.zip` for syntax highlighting, live templates, and basic structure and folding. Use Topaz run configurations to save script arguments and working directories.

    [Set up IntelliJ IDEA :material-arrow-right:](intellij-idea.md)

</div>

## What you need

| If you want to... | What to install or configure |
|---|---|
| Edit with highlighting, snippets, and templates | Install the editor extension. No Topaz executable is required. |
| Run a script or open the interactive console | Install the [`topaz` interpreter](../../download.md) and make sure the extension can find it. |
| Get diagnostics as you type, completion, hover documentation, or go to definition | Install [`topaz-lsp`](../language-server.md) and configure the extension to find it. On IntelliJ IDEA, these features also require the IDE's built-in LSP client. |
| Import preinstalled packages such as Crystal or AppKit | If the extension does not discover the packages, point it at the directory containing the `crystal` and `appkit` folders, not at an individual package. |

`topaz` and `topaz-lsp` are separate executables. The interpreter runs your code ([command-line reference](../command-line.md)). The language server analyzes it in the editor without running it. If you prefer a terminal, the interpreter also includes a [terminal IDE](../terminal-ide.md). Neither editor integration includes a debugger, and finding references or renaming is limited to the active file.

## Check your setup

1. **Check editing.** Open a `.tpz` file and look for syntax highlighting. If the file opens as plain text, check its extension and confirm the editor integration is enabled.
2. **Check execution.** Run the [first script from Get started](../../get-started.md#create-hellotpz) using the editor's run button. If it runs from a terminal but not from the editor, check the extension's interpreter path. If only relative file paths fail, check the run's working directory.
3. **Check language assistance.** Temporarily enter an incomplete declaration in a `.tpz` file. An editor diagnostic should appear without running the script. If execution works but diagnostics or completion are missing, check the language server path and whether language server support is enabled in the editor.

## Build the toolchain from source

Skip this step if you already have the executables you need. To build a missing executable, install Lazarus with Free Pascal and run the corresponding command from the [Topaz Interpreter](https://github.com/Matek0611/Topaz-Interpreter) checkout:

```sh
lazbuild interpreter/tpzx/topazx.lpi --bm=Release
lazbuild interpreter/tpzlsp/topazlsp.lpi --bm=Release
```

The first command builds `topaz`. The second builds `topaz-lsp`. Both write to `release/bin`. The `release` folder of the checkout is the Topaz folder that you install, so `bin`, `packages` and `tools` sit directly in it. The Windows binaries have an `.exe` suffix. The checkout's [preinstalled packages](../../standard-library/preinstalled-packages/index.md) are in `release/packages`.

These commands build the toolchain, not the editor extensions. To build an extension archive or configure executable paths, follow the [VS Code guide](vscode.md) or the [IntelliJ IDEA guide](intellij-idea.md).
