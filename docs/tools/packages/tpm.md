---
icon: material/package-down
description: Install, remove, inspect and pack Topaz packages with tpm, the Topaz package manager.
tags:
    - Tools
    - Packages
---

# tpm, the Topaz package manager

`tpm` installs, removes and inspects [Topaz packages](index.md), much like `pip` does for Python. When you install a package it also installs everything the package [requires](manifest.md#requires). `tpm` is a [program folder](../command-line.md) written in Topaz, so pass the folder to the interpreter:

```powershell
topaz -m tpm [options] command [arguments]
```

`tpm` lives in `tools/tpm` of the [Topaz folder](../index.md#the-topaz-folder), and [`-m` finds it](../command-line.md#run-programs-and-bundled-tools) from any folder. In the examples, `tpm` stands for `topaz -m tpm`. Run it without a command to print the help.

`tpm` installs into the packages directory of the interpreter, which is the `packages` folder beside `bin`. Use `--packages=DIR` to work on another directory. The examples below use one named `pk`.

## Quick start

Suppose that you have two packages. `Greeter` has no requirements, and `Shout` requires `Greeter` 1.0.0 or newer. Pack both into a folder, then install `Shout` from it:

```powershell
tpm pack src\greeter --output=repo
tpm pack src\shout --output=repo
tpm --packages=pk --source=repo install Shout
```

```text
created repo\greeter-1.0.0.tpkg
created repo\shout-0.2.0.tpkg
installed greeter 1.0.0
installed shout 0.2.0
done
```

`Greeter` was installed first, because `Shout` needs it. Save this program as `app.tpz`:

```topaz
use Shout.Loud(Yell);

PrintLine(Yell('topaz'));
```

Run it with the same packages directory:

```powershell
topaz --packages=pk app.tpz
```

```text
HELLO, TOPAZ!
```

## Commands

| Command | Meaning |
|---|---|
| `install NAME` | Find `NAME` in the sources and install it with everything it requires. |
| `install FILE.tpkg` or `install FOLDER` | Install a package archive or a package folder. |
| `uninstall NAME` | Remove a package and its folder. It is refused while another installed package requires it. |
| `list` | List installed packages. |
| `show NAME` | Show the version, description, requirements and location of an installed package, and the packages that require it. |
| `search TEXT` | Search the sources. See [Search](#search). |
| `check` | Verify that the requirements of every installed package are satisfied. |
| `pack FOLDER` | Create `Name-Version.tpkg` from a package folder. |
| `source list`, `source add DIR`, `source remove DIR` | Manage the folders that `install` and `search` look in. |

`install` and `uninstall` accept several names at once and stop at the first problem.

### Options

| Option | Effect |
|---|---|
| `--packages=DIR` | Work on this packages directory instead of the interpreter's own. |
| `--source=DIR` | Search one more source folder for this run. You can repeat it. |
| `--output=DIR` | Folder for the archive that `pack` creates. The default is the working folder. |
| `--json` | Print the result of `list`, `show` or `search` as JSON. |
| `--force` | Let `uninstall` remove a package that other packages still require. |
| `--reinstall` | Install a named package again. Also use it to [update](#update-a-package) one. |

### Exit codes

| Code | Meaning |
|---|---|
| `0` | The command succeeded. |
| `1` | The command failed, or `check` found a problem. |
| `2` | The command is unknown. |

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

`Required by` tells you which installed packages depend on this one. For use in scripts and tools, add `--json` to `show` or `list`:

```powershell
tpm show Shout --json
```

```json
{"name":"shout","version":"0.2.0","description":"Loud greetings","category":"","requires":["greeter>=1.0.0"],"path":"pk\\shout"}
```

`list --json` prints an array of these objects.

```powershell
tpm check
```

```text
All requirements are satisfied
```

`check` lists every requirement that is missing or has the wrong version, and then exits with code 1:

```text
shout requires "greeter", which is not installed
```

## Update a package

`install` leaves a package alone when it is already installed, even if a source has a newer version. Add `--reinstall` to replace it with the newest version that the sources offer:

```powershell
tpm --source=repo install Greeter --reinstall
```

```text
installed greeter 1.1.0
done
```

The option applies to the packages you name, not to the packages they require. If an installed requirement is too old, the install fails, so update that package first. Installing an archive or a folder always replaces the installed copy.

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

A **source** is a folder. It can hold `.tpkg` archives named `Name-Version.tpkg`, and package folders that contain a `package.tpk`. The `packages` folder of the Topaz folder is itself a valid source. No source is set at first.

```powershell
tpm source add \\server\packages
tpm source list
tpm source remove \\server\packages
```

`tpm` saves the full path of each source in `tpm-sources.txt`, in the settings folder of your user account. The list is shared by all packages directories.

Use `--source=DIR` to search one more folder for a single run without saving it.

When several versions satisfy the requirement, `tpm` installs the newest one. If no source offers a matching version, the install fails and the package that needs it is not installed.

### Search

```powershell
tpm --source=repo search greet
```

```text
greeter 1.0.0  (repo)
```

`search` compares the text with the names of archives. For package folders it also looks in the description and the keywords. Leave out the text to list everything that the sources offer.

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
