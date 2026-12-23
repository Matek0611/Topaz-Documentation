---
description: The Topaz plugin adds highlighting, bracket matching, commenting, live templates, and file templates to IntelliJ IDEA.
title: IntelliJ IDEA
tags:
    - Editor Extensions
---

# Topaz for IntelliJ IDEA

The Topaz plugin adds highlighting, bracket matching, commenting, live templates, and file templates to IntelliJ IDEA. It provides basic structure and folding without a language server. IDEs that include the built-in LSP client can also use `topaz-lsp` for completion, diagnostics, quick documentation, and code navigation.

## Install the plugin

1. Obtain the plugin ZIP. To build it from source, open a terminal in `extensions/topaz-intellij-plugin` in the Topaz Interpreter checkout. Run the Gradle wrapper for your platform:

    === "Windows PowerShell"

        ```powershell
        .\gradlew.bat buildPlugin
        ```

    === "macOS or Linux"

        ```sh
        ./gradlew buildPlugin
        ```

    The plugin archive is written to `build/distributions`.

2. Open **Settings > Plugins**, open the gear menu, and select **Install Plugin from Disk**. Select the ZIP without extracting it.
3. Open a Topaz project or create a `.tpz` file to verify highlighting.

## Configure the toolchain

Open **Settings > Languages & Frameworks > Topaz**. Set the interpreter path to run scripts and the language server path to enable editing assistance. If the project uses preinstalled packages, set **Packages directory** to the folder containing the packages, not an individual package folder.

Empty executable paths use `TOPAZ_HOME`, then the `bin` folder of a Topaz folder in a trusted project or up to three parent directories (in a source checkout that folder is `release`), then `PATH`. By default, the packages directory sits alongside the executable's directory, as in `packages` beside `bin` in the Topaz folder.

To use a [package set](../packages/index.md#package-sets), enter it in **Package set**. Run configurations pass it to the interpreter as `--package-set`. Set **Package manager (tpm main.tpz)** to the `main.tpz` file of [tpm](../packages/tpm.md) when the plugin cannot find it.

The **Topaz Packages** tool window, on the right side, shows the installed packages and uses `tpm` to install and remove them.

## Create and run a script

In the Project tool window, use **New > Topaz File** and select a script, module, GUI application, or package manifest. Use the gutter run icon on a script for a quick run. Use a Topaz run configuration when you need to keep script arguments or a working directory. When the interpreter supplies a source location for an error, use the link in the run output to open it.

Use **Tools > Topaz Interactive Console** to start the interpreter in interactive mode.

### Run configuration fields

| Field | What to provide |
|---|---|
| **Script** | The `.tpz` entry point to execute. |
| **Program arguments** | Arguments for the script, not switches for the interpreter. |
| **Working directory** | The directory from which the program should resolve relative paths. |
| **Optimization level** | Leave it at the default or choose a level from `0` to `4`. |
| **Interpreter options** | Switches for Topaz itself, applied before the script path. |
| **Environment variables** | Values supplied to the process. Choose whether to inherit the parent environment. |

For example, set **Script** to `hello.tpz` from [Get started](../../get-started.md) and choose the directory containing the file as the **Working directory**. The run console should show `Hello, Jan Kowalski!`. If you change a run configuration and get a different result from the command line, check the working directory and environment before changing the script.

## Check feature availability

| If you can edit but cannot... | Check |
|---|---|
| Run a script or start the interactive console | Verify that the plugin can find the `topaz` executable. |
| Get completion, diagnostics, or quick documentation | Verify that the IDE includes its built-in LSP client and that the plugin can find `topaz-lsp`. |
| Rename a symbol from the editor | Editor rename requires IDE 2026.1 or later. Rename and Find Usages are limited to one file. |

See [Extensions](index.md) for instructions to build missing executables.
