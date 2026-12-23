---
icon: material/package-variant
description: How the interpreter finds packages and resolves use statements, how to create, install and share a package, and the tpm package manager.
tags:
    - Tools
    - Packages
---

# Packages

A package is a directory of Topaz module files plus a `package.tpk` manifest. The [preinstalled packages](../../standard-library/preinstalled-packages/index.md) (`AppKit`, `Crystal`, `REST`, and the native bindings) use the same format as packages you write yourself. The [manifest reference](manifest.md) lists every key.

Unlike the built-in `Core` modules, package modules are loaded from source when a program imports them. Use [tpm](tpm.md), the Topaz package manager, to install packages and the packages they depend on.

## Import from a package

```topaz
use AppKit.Events(SubscriberCount);

PrintLine(SubscriberCount('document.saved'));
```

The first name is the package (`AppKit`), the rest names the module (`Events`), and the parenthesized list names what to import. Package, module, and file names are matched without regard to case, so `use appkit.events(subscribercount)` also works.

## How a package is found

The interpreter keeps one *packages directory*. Its default is `../packages/` relative to the `topaz` executable. `-p` or `--packages` replaces it for one run. See [Command-line interpreter](../command-line.md#choose-the-package-directory).

1. At startup the interpreter loads the manifest of every direct subdirectory of the packages directory that contains a `package.tpk`.
2. When a `use` statement names a package that is not loaded, the interpreter searches the packages directory again, ignoring case. Folders next to the importing script and in the working directory are **not** searched.
3. If no manifest is found, the program stops with `TR022: Package "Name" could not be located and loaded`.

A manifest that cannot be parsed or an incompatible package stops the program with a message that points at the manifest. A `-p` directory that does not exist is ignored.

## How a module is found

After the package is known, `Package.Module` is resolved to a file named `Module.tpz` in the folders listed by the manifest's [`contains`](manifest.md#contains) entry, searching their subfolders as well. The first match wins.

| Import | File searched for |
|---|---|
| `use Greeter.Hello(Greet)` | `Hello.tpz` |
| `use Greeter.Deep.Name(Twice)` | `Deep.Name.tpz` — a dotted module name stays in one file name |

If the file is missing, the program stops with `TR026: Module "Package.Module" could not be found in its package`. A module file outside every `contains` folder is not found.

## Create a package

Create a directory with a manifest and modules:

```text
packages/
  Greeter/
    package.tpk
    lib/
      Hello.tpz
```

`packages/Greeter/package.tpk`:

```text
package Greeter;
  version := '1.0.0';
  compatibility >= '2026.1';
  description := 'Greeting helpers';
  contains := 'lib';
end.
```

`packages/Greeter/lib/Hello.tpz`:

```topaz
module Hello;

function Greet(AName: String): String;
  Result := 'Hello, ' + AName + '!';
end;
```

`app.tpz`:

```topaz
use Greeter.Hello(Greet);

PrintLine(Greet('Topaz'));
```

Run it from the directory that holds `packages`:

```powershell
topaz -p .\packages app.tpz
```

The output is `Hello, Topaz!`. The module declares its own name with `module Hello;`. See [Source files](../../language-reference/lexical-structure/source-files.md) for module structure.

!!! tip "Use a package without installing it"
    Keep the package folder in your project and pass its parent directory with `-p`. Pass the directory *containing* package folders, not a package folder itself.

## Troubleshooting

| Message | Cause | What to check |
|---|---|---|
| `TR022` Package could not be located and loaded | No `package.tpk` under the name you imported. | The `-p` path, the folder name, and that the manifest is named exactly `package.tpk`. |
| `TR026` Module could not be found in its package | No `Module.tpz` inside a `contains` folder. | The file name, the `contains` paths, and dotted module names. |
| `TR025` Package is incompatible | The manifest's `compatibility` rule rejects the interpreter version. | `topaz --version` and the [compatibility rule](manifest.md#compatibility). |
| `TR036` Package requires another package | A package in `requires` is missing or too old. | Run `tpm check`, then `tpm install` the missing package. See [requires](manifest.md#requires). |
| `TS009` Illegal assignment in `package.tpk` | An unknown manifest key. | The [list of keys](manifest.md#keys). |

## Declare dependencies

A package states the packages it needs with `requires` in its manifest. Each entry is a package name, optionally followed by a version rule.

```text
package Shout;
  version := '0.2.0';
  requires := 'Greeter' >= '1.0.0';
  contains := 'lib';
end.
```

When a program imports `Shout`, the interpreter checks that `Greeter` is available and new enough. A missing package stops the program with `TR036`:

```text
Error TR036: The package "shout" requires the package "greeter", which is not available.
```

An installed package that is too old stops the program the same way. [tpm](tpm.md) installs the requirements for you. See [requires](manifest.md#requires) for the syntax.

## Package sets

A package set is a bundle of packages that you pass for one run with `--package-set`. It is either a `.zip` archive or a folder with one sub-folder per package.

```powershell
topaz --package-set=tools.zip app.tpz
topaz --package-set=.endor app.tpz
```

- Packages from the set take precedence over packages with the same name in the packages directory.
- An archive is unpacked once into a cache folder under the system temporary folder, so repeated runs are fast.
- A set that does not exist is an error and the program does not run.
- Requirements are checked across the set and the packages directory together.

Use a package set to ship an application together with its dependencies, or to try a package without installing it.

## Install and share packages

[tpm](tpm.md) installs a package by name, installs everything it requires, and lists, inspects and removes installed packages. It also builds `.tpkg` archives that you can hand to other people.

```powershell
topaz tools\tpm install Shout
```

## Limits

- There is no central registry. A *source* is a folder that holds `.tpkg` archives or package folders, so you can share one on a network drive or in a repository.
- Package, module and file names are matched without regard to case.
