---
title: Visual Studio Code
tags:
    - Editor Extensions
---

# Topaz for Visual Studio Code

The Topaz extension adds syntax highlighting, bracket matching, auto-indent, snippets, and a basic outline to VS Code. With [`topaz-lsp`](../tools/language-server.md), it also provides semantic highlighting, completion, hover documentation, signature help, formatting, and inline diagnostics.

## Install the extension

1. Obtain the Topaz `.vsix` file. If you need to build it, run `python package.py` from `extensions/topaz-vscode-plugin` in the Topaz Interpreter source checkout. The script writes the archive to `dist`.
2. Open the Command Palette and choose **Extensions: Install from VSIX...**, then select the archive.
3. Open a `.tpz` file. Its language mode should show **Topaz**.

## Configure the interpreter and language server

Open Settings and search for `@ext:Matek0611.topaz`. Set only the paths that VS Code cannot discover:

| Setting | Value |
|---|---|
| `topaz.interpreterPath` | Path to the `topaz` executable for script execution and the console. |
| `topaz.serverPath` | Path to the `topaz-lsp` executable for editing features. |
| `topaz.packagesPath` | Package root containing folders such as `crystal` and `appkit`. |
| `topaz.useLanguageServer` | Enabled by default. Turn it off for syntax-only editing without the language server. |
| `topaz.messageLanguage` | `en`, `pl`, or `auto`. Defaults to `en`. |
| `topaz.indentWidth` | Formatter indent width. Defaults to two spaces. |

With no explicit executable path, the extension searches `TOPAZ_HOME/bin`, `TOPAZ_HOME`, `release/bin` in a trusted workspace or up to three parent directories, then `PATH`. An invalid explicit path is reported instead of being replaced by an automatically discovered path. By default, the package directory sits alongside the executable's directory, as in `release/packages` beside `release/bin`.

## Run a script

Open a `.tpz` file and select the run button in the editor toolbar or invoke **Topaz: Run Topaz Script** from the Command Palette. To try expressions without saving a script, use **Topaz: Open Interactive Console**. **Topaz: New Topaz File...** starts a script, module, GUI application, or package manifest from a template.

For repeatable runs, save a Topaz task in `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Run Topaz main script",
      "type": "topaz",
      "script": "${workspaceFolder}/main.tpz",
      "args": ["example"]
    }
  ]
}
```

Choose **Tasks: Run Task** and select **Run Topaz main script**. The task passes `example` as a program argument and uses the script's directory as the default working directory. Topaz tasks use the `$topaz` problem matcher. Errors appear in **Problems** when the interpreter reports a file and line.

### Task fields

| Field | What it controls |
|---|---|
| `script` | Required `.tpz` file to execute. A relative path is resolved from the task's workspace folder. |
| `args` | Program arguments passed after the script path. Keep each argument in a separate array item. |
| `interpreterOptions` | Options passed before the script path. Attach values with `=`, as in `--friendly-errors=false`; a detached value is read as the script name. See the [command-line reference](../tools/command-line.md#options). |
| `cwd` | Working directory for the process. Set this when your program opens relative paths from a different directory. |
| `env` | Environment variables supplied to the task process. |
| `optimizationLevel` | Optional interpreter optimization level from `0` to `4`. |

### Check source diagnostics

With the language server enabled, create a `.tpz` file and enter the following invalid declaration:

```topaz
var Count := ;
```

The editor should report a diagnostic without running the script. Replace it with `var Count := 0;` to clear the error. This checks the language server independently of the interpreter and task problem matcher.

## Troubleshoot editing and execution

- If highlighting works but completion does not, check `topaz.serverPath` and `topaz.useLanguageServer`, then run **Topaz: Restart Language Server**.
- If a script cannot start, check `topaz.interpreterPath` and the workspace trust state. Restricted Mode disables script execution and ignores workspace settings for Topaz paths.
- If a reference search or rename does not reach another file, that is a current limitation. These operations are limited to the active file.

See [Extensions](index.md) for instructions to build missing executables.
