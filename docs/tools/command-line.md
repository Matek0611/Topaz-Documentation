---
icon: material/console-line
description: Run scripts, start the terminal IDE, and control the interpreter with command-line options.
tags:
    - Tools
    - Command Line
---

# Command-line interpreter

The `topaz` executable runs scripts, evaluates inline code, starts an interactive session, and opens the [terminal IDE](terminal-ide.md).

```text
topaz [options] [file] [arguments]
```

Options come first. The first argument that is not an option is the script file, and everything after it is passed to the script untouched.

## Run a script, inline code, or a session

| Goal | Command | Result |
|---|---|---|
| Run a script | `topaz hello.tpz` | Compiles and runs `hello.tpz`. |
| Pass arguments to a script | `topaz tool.tpz one two` | The script sees `tool.tpz`, `one`, and `two` from [`Core.OS.Arguments()`](../standard-library/core-library/operating-system-services/index.md). |
| Run inline code | `topaz -c "PrintLine(6 * 7);"` | Runs the text and prints `42`. |
| Start an interactive session | `topaz -i` | Prints the version banner, then prompts with `>>> `. |
| Open the terminal IDE | `topaz --tui` | See [Terminal IDE](terminal-ide.md). |
| Run a program folder | `topaz -m myapp` | Runs `main.tpz` in that folder. See [Run programs and bundled tools](#run-programs-and-bundled-tools). |
| Run a bundled tool | `topaz -m tpm list` | Runs a [tool that ships with Topaz](#run-programs-and-bundled-tools) from any folder. |
| Build an executable | `topaz --build=hello.tpz` | See [Standalone executables](standalone-executables.md). |
| Show the version or help | `topaz --version`, `topaz --help` | Prints the text and exits. |

Running `topaz` without a file or inline code prints the version banner and returns.

### Run programs and bundled tools

A *program* is a `.tpz` file, or a folder that holds a `main.tpz` file. You can name it directly or with `-m` (`--module`). Both forms work the same way, and everything after the name is passed to the program:

```powershell
topaz -m report.tpz sales.csv
```

When the name is a relative path and nothing by that name exists in the current folder, the interpreter looks for it in two more places:

1. the [Topaz folder](index.md#the-topaz-folder), which is the folder above `bin`
2. the `tools` folder inside it

This is why the bundled tools and tests run from any folder:

| Command | Runs |
|---|---|
| `topaz -m tpm list` | [tpm](packages/tpm.md), the package manager |
| `topaz -m tvide` | The [Visual IDE](visual-ide/index.md) |
| `topaz -m tests` | The test scripts that need no user input |
| `topaz -m tests language gpu` | Only the named test folders |

A file or folder in the current directory always wins. If you have your own folder called `tests`, `topaz -m tests` runs yours.

The interpreter does not add an extension for you. Write `topaz -m report.tpz`, not `topaz -m report`.

### Interactive session

In interactive mode, enter one or more lines and finish the block with an empty line to run it. Variables and functions stay defined for later blocks in the same session:

```text
>>> var X := 20;
PrintLine(X + 1);

21
>>> PrintLine(X * 2);

40
>>> exit 4;

```

`exit;` ends the session. `exit 4;` ends it and makes `4` the process exit code.

## Options

| Option | Value | Effect |
|---|---|---|
| `-?`, `-h`, `--help` | none | Print the option list and exit. |
| `-w`, `--version` | none | Print the version, build date, and target, then exit. Note that `-v` is *not* the short form of `--version`. |
| `-i`, `--interactive` | none | Start the [interactive session](#interactive-session). |
| `--tui` | none | Start the [terminal IDE](terminal-ide.md). Implies interactive mode. |
| `-c`, `--code` | source text | Run the given source. With `--tui`, open it in a new editor tab instead. |
| `-m`, `--module` | file or folder | [Run a program](#run-programs-and-bundled-tools). With `--tui`, open the file in the initial editor tab instead. |
| `-p`, `--packages` | directory | Directory that contains package folders. See [Packages](packages/index.md). |
| `--package-set` | `.zip` file or folder | Load packages from a [package set](packages/index.md#package-sets). Its packages take precedence over the packages directory. |
| `-O`, `--optimization-level` | `0`–`4` | Select the bytecode and JIT [optimization level](../language-reference/runtime/optimization.md). |
| `-d`, `--disassemble` | optional file | Write the compiled bytecode listing to a file. See [Inspect bytecode](#inspect-bytecode). |
| `-v`, `--verbosity` | `s`/`silent`, `m`/`moderate`, `l`/`loud` | Choose which interpreter notifications are shown. The default is `moderate`. |
| `-l`, `--language` | `en`, `pl`, `auto`, a code, or a `.po` path | Select the language of messages. See [Localization](localization.md). |
| `--export-translations` | file | Write a translation template and exit. See [Localization](localization.md#create-a-translation). |
| `--friendly-errors` | `true` or `false` | Show or hide source snippets in error messages. The default is `true`. |
| `--build` | `.tpz` or `.tpzproj` file | Build a [standalone executable](standalone-executables.md) and exit. Not listed by `--help`. |
| `--app-name` | text | Set the default application name. |
| `--virtual-terminal` | none | Force virtual-terminal (ANSI) processing for console formatting. |

Option names are not case-sensitive.

!!! warning "Attach option values with `=`"
    The scanner that separates options from script arguments only knows to skip a detached value for `-v`, `-p`, `-l`, `-c`, `-d`, and `-m` options. Attach other values with `=` or directly, for example `-O2` or `--friendly-errors=false`. Writing `-O 2 script.tpz` makes the interpreter treat `2` as the script and fail with `Cannot open or read file "2"`. Prefer the `--name=value` form everywhere.

!!! warning "Bare `--disassemble` consumes the next word"
    `--disassemble` takes an optional file name. Written as `topaz --disassemble script.tpz`, the interpreter treats `script.tpz` as the output file and then waits in interactive mode. Always give an explicit target, such as `--disassemble=listing.txt`.

## Exit codes

| Situation | Exit code |
|---|---|
| The script finishes normally | `0` |
| A compile-time or runtime error is reported | `1` |
| The script runs `exit Code;` | `Code` |

Errors are written to standard error. Use the exit code in shell scripts. Do not parse the message text, which changes with the selected language and the `--friendly-errors` option.

## Read and control diagnostics

By default an error shows its code, the source position, and a snippet that points at the failing token:

```text
Error TS005: Illegal expression.
  --> bad.tpz:1:14
   |
 1 | var Count := ;
   |              ^
```

With `--friendly-errors=false`, the same error is a single line:

```text
<bad.tpz>(1,14): Error TS005: Illegal expression.
```

Use the compact form when another tool parses the output. Error codes start with `TS` for syntax errors and `TR` for runtime errors, for example `TR022` (package could not be located) and `TR026` (module not found in its package).

`--verbosity` controls interpreter *notifications* such as warnings emitted by the VM. It does not suppress the error that stops your script: a failing script still reports a message and returns exit code `1` with `--verbosity=silent`.

Declaration hints such as `deprecated`, `experimental`, `unimplemented`, and `platform` produce notifications when a program uses the marked element. See [Keywords](../language-reference/lexical-structure/keywords.md).

## Inspect bytecode

`--disassemble=listing.txt` writes the bytecode that the compiler emitted for the program. Use it to see what an [optimization level](../language-reference/runtime/optimization.md) does to code:

```powershell
topaz -O0 --disassemble=o0.txt program.tpz
topaz -O2 --disassemble=o2.txt program.tpz
```

!!! note "Experimental"
    The listing format is an implementation detail and may change between builds. In the current build, a run with `--disassemble` writes the listing but does not show the program's console output. Do not use the option for normal runs.

## Choose the package directory

The interpreter looks for packages in `../packages/` relative to the `topaz` executable. Use `-p` when your packages are elsewhere:

```powershell
topaz -p .\packages events.tpz
```

A `-p` directory that does not exist is ignored and the default stays in effect. See [Packages](packages/index.md) for how a `use Package.Module(...)` import is resolved.

## Source encoding

Save source files as UTF-8 **without** a byte-order mark. A file that starts with a BOM is rejected with `Illegal character` at line 1. Some Windows editors, and `Set-Content -Encoding utf8` in Windows PowerShell, add a BOM.
