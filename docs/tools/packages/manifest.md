---
icon: material/file-cog-outline
description: Reference for the package.tpk manifest format.
tags:
    - Tools
    - Packages
---

# Package manifest reference

Every package has a `package.tpk` file in its root directory. A manifest uses Topaz token syntax: a `package` header, `key := value;` entries, and a closing `end.`.

```text
package AppKit;
  version := '0.2.0';
  compatibility >= '2026.1';

  authors := 'Matek0611';
  description := 'Application building blocks: event bus, log and settings';
  readme := '';
  category := 'Tools';
  keywords := 'events', 'log', 'settings';

  contains := '.';
end.
```

The package name after `package` must be an identifier. It is what programs write in `use Name.Module(...)`.

Values are string or character literals. Adjacent literals can be joined with `+` to build long text. Doc comments are ignored.

## Keys

| Key | Value | Required | Notes |
|---|---|---|---|
| `version` | `'Major.Minor.Revision'` with an optional fourth hexadecimal build part | No | Missing parts are `0`. An invalid version is a syntax error. |
| `compatibility` | An operator and `'Year.Release'` | No | Checked against the interpreter. See [compatibility](#compatibility). |
| `authors` | Comma-separated names, each optionally followed by a contact in parentheses | No | `authors := 'Ann' ('ann@example.com'), 'Bob';` |
| `description` | String | No | One-line summary. |
| `readme` | String | No | A file name relative to the package, whose text is loaded, or literal text if no such file exists. |
| `category` | String | No | Free-form, for example `Tools`, `GUI`, or `System`. |
| `keywords` | Comma-separated strings | No | Stored lowercase, sorted, and deduplicated. |
| `contains` | Comma-separated directories relative to the package | No | Where modules are searched. Defaults to the package directory. |
| `requires` | Package names, each with an optional version rule | No | Checked when the package is imported and used by [tpm](tpm.md). See [requires](#requires). |

Key names are not case-sensitive. An unknown key is an `Illegal assignment` syntax error. A missing `;` or `end.` is a syntax error that points at the manifest line.

## compatibility

`compatibility` restricts which interpreter releases may load the package. The version has exactly two numeric parts, matching the interpreter's `Year.Release` number as shown by `topaz --version` (for example `2026.1`).

| Written as | Package loads when the interpreter is |
|---|---|
| `compatibility >= '2026.1';` | 2026.1 or newer |
| `compatibility > '2026.1';` | newer than 2026.1 |
| `compatibility <= '2026.1';` | 2026.1 or older |
| `compatibility < '2026.1';` | older than 2026.1 |
| `compatibility = '2026.1';` | exactly 2026.1 |
| `compatibility <> '2026.1';` | any other release |

If the rule is not met, an import fails with `TR025: The package "name" version x.y.z is incompatible with the current Topaz environment configuration.` Use `>=` with the oldest release you tested.

## contains

`contains` lists directories, relative to the package, in which module files are searched recursively. Without it, the whole package directory is searched. Use it to keep helper files such as tests or documentation out of the module search:

```text
contains := 'src', 'generated';
```

## requires

`requires` lists the packages that this package needs. Separate the entries with commas. After a name you can add an operator and a version in quotes.

```text
requires := 'StdC' >= '1.0', 'AppKit';
```

| Entry | Satisfied when |
|---|---|
| `'AppKit'` | Any version of `AppKit` is available. |
| `'StdC' >= '1.0'` | `StdC` 1.0 or newer is available. |
| `'StdC' < '2.0'` | `StdC` is older than 2.0. |
| `'Json' = '1.2.0'` | `Json` is exactly 1.2.0. |

The operators are `<`, `<=`, `>`, `>=`, `=` and `<>`. Versions have the same `Major.Minor.Revision` form as the `version` key. Names are not case-sensitive.

The interpreter checks the requirements when a program imports the package. A missing or too old package stops the program with `TR036`. [tpm](tpm.md) reads `requires` to install the dependencies before the package itself, and refuses to remove a package that another installed package needs. `tpm check` verifies all installed packages at once.

## Minimal manifest

The smallest working manifest is the header and the end marker:

```text
package Tools;
end.
```

It loads with no compatibility check, and every module under the package directory is importable.

## Duplicate keys

The interpreter does not currently reject a repeated key, and list keys such as `authors` and `keywords` accumulate every occurrence. Declare each key once.
