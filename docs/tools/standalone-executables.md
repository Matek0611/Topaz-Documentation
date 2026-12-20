---
icon: material/package-up
description: Build a program and the packages it uses into one executable.
tags:
    - Tools
    - Packages
status: new
---

# Standalone executables

`topaz --build` writes one file that holds the interpreter, your program and the packages it uses. The result runs on a machine that has no Topaz installation.

```bash
topaz --build=hello.tpz
./hello one two
```

The command prints the path of the file it wrote. Arguments given to the built program reach [`Core.OS.Arguments()`](../standard-library/core-library/operating-system-services/index.md) after the script path. When it starts, the program unpacks itself into a per-user cache folder and runs from there, so `ScriptPath()` points into that cache and not to your source folder.

## Options

Attach every value with `=`. These options are not listed by `topaz --help`.

| Option | Effect |
|---|---|
| `--build=<file>` | A `.tpz` program or a `.tpzproj` project to build. |
| `--build-output=<file>` | Where to write the result. Without it a `.tpz` file builds next to itself and a project builds into `build/`. |
| `--build-target=windows\|linux\|macos` | The system to build for. Defaults to the current one. |
| `--build-stub=<file>` | A specific Topaz interpreter to copy into the result. |
| `-p`, `--packages` | Where to look for the packages the program uses. |

A missing input or interpreter is reported on standard error with exit code `1`.

## Build for another system

A build for another system copies that system's `topaz` from `stubs/<target>/` in the [Topaz folder](index.md#the-topaz-folder): `stubs/windows/topaz.exe`, `stubs/linux/topaz` or `stubs/macos/topaz`. The `TOPAZ_STUBS` environment variable names other folders. Use the same Topaz version as the one that builds. A Linux or macOS executable built on Windows has no execute permission, so set it on the target.

## Project files

A `.tpzproj` file is a list of `key=value` lines. Lines that start with `#` are ignored. Paths are relative to the project file.

```text
name=hello
kind=console
main=hello.tpz
output=build/hello
```

| Key | Meaning |
|---|---|
| `name` | Application name. |
| `kind` | `console`, `gui` or `package`. A package cannot be built into an executable. |
| `main` | Main program file. Required. |
| `output` | Result path. |
| `include` | An extra file or folder to pack into the executable. Repeat the key for more than one. |
| `copy` | A file or folder to copy next to the result. |
| `package` | An extra package to pack, for one that no `use` statement names directly. |
| `optimization` | [Optimization level](../language-reference/runtime/optimization.md), `0` to `4`. |
| `target` | `windows`, `linux`, `macos` or `current`. `--build-target` takes precedence. |
| `version`, `build-number` | Application version (default `1.0.0`) and build number. |
| `identifier`, `company`, `description`, `copyright` | Application metadata. |
| `icon` | A PNG, ICO or ICNS file. |
| `prebuild-command` | A command to run in the project folder before the build. |
| `sign`, `sign-command` | macOS signing identity, and a command that signs the result. `{file}` stands for the result path. |

## What each system gets

| Target | Result of a `gui` project | Platform keys |
|---|---|---|
| Windows | An `.exe` without a console window. | `win-console`, `win-product-name`, `win-file-version`, `win-trademarks`, `win-execution-level` (`asInvoker`, `highestAvailable`, `requireAdministrator`), `win-dpi` (`permonitor`, `system`), `win-long-paths`, `win-utf8`, `win-sign-command` |
| macOS | An `.app` bundle. | `mac-display-name`, `mac-category`, `mac-minimum-system`, `mac-camera-usage`, `mac-microphone-usage`, `mac-agent`, `mac-single-instance`, `mac-light-only`, `mac-low-resolution`, `mac-url-scheme`, `mac-document-extensions`, `mac-hardened-runtime`, `mac-entitlements` |
| Linux | An executable and a `<name>-install.sh` script that adds a menu entry. | `linux-generic-name`, `linux-categories`, `linux-keywords`, `linux-mime-types`, `linux-wm-class`, `linux-startup-notify`, `linux-terminal`, `linux-autostart` |

A `console` project produces a plain executable on every system.

A macOS `.app` built on macOS is signed for local use unless `sign` names an identity. It is not notarized. Other executables are signed only by your signing command.

The [Visual IDE](visual-ide.md) edits these settings in its project options.
