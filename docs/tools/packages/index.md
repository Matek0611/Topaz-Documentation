---
icon: material/package-variant
status: new
description: How the interpreter finds packages and resolves use statements, and how to create your own package.
tags:
    - Tools
    - Packages
    - Partial Support
---

# Packages

A package is a directory of Topaz module files plus a `package.tpk` manifest. The [preinstalled packages](../../standard-library/preinstalled-packages/index.md) (`AppKit`, `Crystal`, `REST`, and the native bindings) use the same format as packages you write yourself. The [manifest reference](manifest.md) lists every key.

Unlike the built-in `Core` modules, package modules are loaded from source when a program imports them.

## Import from a package

```topaz
use AppKit.Events(SubscriberCount);

PrintLine(SubscriberCount('document.saved'));
```

The first name is the package (`AppKit`), the rest names the module (`Events`), and the parenthesized list names what to import. Package, module, and file names are matched without regard to case, so `use appkit.events(subscribercount)` also works.

## How a package is found

The interpreter keeps one *packages directory*. Its default is `../packages/` relative to the `topaz` executable; `-p` or `--packages` replaces it for one run. See [Command-line interpreter](../command-line.md#choose-the-package-directory).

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
| `TR025` Package is incompatible | The manifest's `compatibility` rule rejects the interpreter version, or a `requires` check failed. | `topaz --version` and the [compatibility rule](manifest.md#compatibility). |
| `TS009` Illegal assignment in `package.tpk` | An unknown manifest key. | The [list of keys](manifest.md#keys). |

## Limits

!!! warning "Partial support"
    Package management in this release is a loader, not a package manager. There is no install, update, or dependency-resolution command, and no registry. Compressed package sets (`--package-set`) are not implemented yet, and the manifest `requires` entry does not work reliably. See the [manifest reference](manifest.md#requires).
