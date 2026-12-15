---
icon: material/package-down
description: Install, remove, inspect and pack Topaz packages with tpm, the Topaz package manager.
tags:
    - Tools
    - Packages
---

# tpm, the Topaz package manager

`tpm` installs, removes and inspects [Topaz packages](index.md), much like `pip` does for Python. When you install a package it also installs everything the package [requires](manifest.md#requires). `tpm` is a Topaz script, so it runs on the interpreter:

```powershell
topaz tools\tpm\tpm.tpz [options] command [arguments]
```

The target is the interpreter's packages directory. Pass it with `--packages=DIR`. The default is `..\packages` relative to the working folder. Paths in this page are relative to the Topaz folder. In the examples below `tpm` stands for `topaz --packages=DIR tools\tpm\tpm.tpz`.

## Quick start

Suppose that you have two packages. `Greeter` has no requirements, and `Shout` requires `Greeter` 1.0.0 or newer. Pack both into a folder, then install `Shout` from it:

```powershell
tpm pack src\greeter --output=repo
tpm pack src\shout --output=repo
tpm --source=repo install Shout
```

```text
created repo\greeter-1.0.0.tpkg
created repo\shout-0.2.0.tpkg
installed greeter 1.0.0
installed shout 0.2.0
done
```

`Greeter` was installed first, because `Shout` needs it. A program can use the result right away:

```topaz
use Shout.Loud(Yell);

PrintLine(Yell('topaz'));
```

```text
HELLO, TOPAZ!
```

## Commands

| Command | Meaning |
|---|---|
| `install NAME` | Find `NAME` in the sources and install it with everything it requires. |
| `install FILE.tpkg` or `install FOLDER` | Install a package archive or a package folder. |
| `uninstall NAME` | Remove a package. It is refused while another installed package requires it. |
| `list` | List installed packages. |
| `show NAME` | Show the version, description, requirements and the packages that require it. |
| `search TEXT` | Search the sources by name, description and keywords. |
| `check` | Verify that the requirements of every installed package are satisfied. |
| `pack FOLDER` | Create `Name-Version.tpkg` from a package folder. |
| `source list`, `source add DIR`, `source remove DIR` | Manage the folders that `install` searches. |

### Options

| Option | Effect |
|---|---|
| `--packages=DIR` | The packages directory to work on. |
| `--source=DIR` | Search one more source folder for this run. |
| `--output=DIR` | Folder for the archive that `pack` creates. |
| `--json` | Print `list` as JSON, for tools. |
| `--force` | Let `uninstall` remove a package that other packages still require. |
| `--reinstall` | Install a package again even if it is already installed. |

Names are not case-sensitive. `tpm` prints names in lowercase.

## Inspect packages

```powershell
tpm list
```

```text
greeter 1.0.0  Greeting helpers
shout 0.2.0  Loud greetings
```

```powershell
tpm show Greeter
```

```text
Name: greeter
Version: 1.0.0
Description: Greeting helpers
Category:
Keywords: greeting,text
Requires:
Location: pk\greeter
Required by: shout
```

`Required by` tells you which installed packages depend on this one. With `--json`, `list` prints one object per package with `name`, `version`, `description`, `category`, `requires` and `path`.

```powershell
tpm check
```

```text
All requirements are satisfied
```

`check` reports every installed package whose requirements are missing or too old.

## Remove a package

```powershell
tpm uninstall Greeter
```

```text
error: "greeter" is required by: shout (use --force to remove it anyway)
```

Remove `Shout` first, and then `Greeter`:

```powershell
tpm uninstall Shout
tpm uninstall Greeter
```

```text
removed shout 0.2.0
removed greeter 1.0.0
```

## Sources

A **source** is a folder. It can hold `.tpkg` archives named `Name-Version.tpkg`, and package folders that contain a `package.tpk`. The `packages` folder of the Topaz folder is itself a valid source. `install` and `search` look in every source.

```powershell
tpm source add \\server\packages
tpm source list
tpm source remove \\server\packages
```

Use `--source=DIR` to search one more folder for a single run without saving it.

`tpm` installs a version that satisfies the requirements. If no source offers a matching version, the install fails:

```text
error: no source offers "nothing"  0.0.0
```

## Create a package archive

`tpm pack FOLDER` reads the folder's `package.tpk` and writes `Name-Version.tpkg` to the `--output` folder. A `.tpkg` is a zip archive with one top-level folder, the package folder. You can share it, put it in a source, or install it directly:

```powershell
tpm install repo\shout-0.2.0.tpkg
```

!!! warning "Archives are checked"
    `tpm` rejects an archive that contains absolute paths or `..` entries, so a package cannot write outside its own folder.

## Run without installing

To try a package, or to ship an application with its dependencies, use a [package set](index.md#package-sets) instead of installing:

```powershell
topaz --package-set=tools.zip app.tpz
```

## See also

- [Packages](index.md) for how the interpreter finds packages and modules.
- [Package manifest reference](manifest.md) for `version`, `requires` and the other keys.
- [Command-line interpreter](../command-line.md) for `--packages` and `--package-set`.
