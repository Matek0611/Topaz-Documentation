---
description: Save Topaz source as UTF-8, conventionally with the .tpz extension.
icon: material/file-document-multiple-outline
tags:
    - Lexical Structure
    - Language Reference
---

# Source Files

## Encoding

Save Topaz source as UTF-8, conventionally with the `.tpz` extension. Source files contain declarations, statements, comments, and preprocessor directives.

## Newlines and semicolons

Newlines separate physical lines but do not end most statements. Use a semicolon where the grammar requires a statement terminator. A call can span several lines without changing its meaning.

```topaz
var A := 1;
var B := A + 2;
PrintLine(B);
```

## Packages and modules

A script does not require a header. A module file can start with a `module` declaration. The declared name must match its filename or path as seen by the loader. Package metadata belongs in a separate `package.tpk` manifest, not in the body of a script.

Use `use` to import names from a module or namespace:

```topaz
use Core.Text(Upper as UppercaseText, Lower);
use Core.Math(*);
```

Use `(*)` to import all exported members or `(Name as Alias)` to rename an imported member locally. Omit the member list to load the module without importing its members into the local scope. Use the `use module` form to load a module file directly and the `use package` form to load a package. In either form, an `in` clause supplies the path.

Prefer a selective import when a file needs only a few functions. It makes dependencies visible and lets you choose distinct local names when modules export similarly named members.

```topaz
use Core.Text(Upper as UppercaseText);
var Heading := UppercaseText(
  'monthly report'
);
PrintLine(Heading);
```

The alias is local to the importing code. The source module still exports the original name `Upper`.

### Load a module beside your script

Save these files in the same directory. Run `main.tpz`, not the module file.

=== "LabelTools.tpz"

    ```topaz
    module LabelTools;

    function LabelFor(Id: String): String;
      Result := 'Item ' + Id;
    end;
    ```

=== "main.tpz"

    ```topaz
    use module LabelTools(LabelFor);

    PrintLine(LabelFor('42'));
    ```

The output is `Item 42`. Use `use module LabelTools(LabelFor) in 'helpers'` if you move the module under `helpers`. If a relative `in` directory exists under the process working directory, it takes precedence over a directory of the same name beside the importing file. Keep module file names aligned with their declarations and check both locations when an import resolves unexpectedly.

## Compilation units

Topaz supports script-style top-level statements as well as declarations. Top-level statements run as the script's entry point. Put imports and definitions before the code that uses them to make dependencies clear.

## Preprocessor directives

Directives are delimited by `|`. Use `define` to declare a symbol, `value` to substitute its value, and `if`/`else`/`end` to include source conditionally. `def(Name)` tests whether a symbol is defined. `ndef(Name)` tests the opposite.

```topaz
|define COUNT := 3|
|if def(COUNT)|
PrintLine(|value COUNT|);
|else|
PrintLine(0);
|end|
```

The example prints `3`. The inactive branch is omitted before normal parsing. See [Preprocessor Directives](preprocessor.md) for parameterized macros, platform checks, and diagnostics.

## Syntax

```bnf
<Source File> ::= ["module" <Dotted Name> ";"] {<Top-Level Item>}
<Top-Level Item> ::= <Use Declaration> | <Declaration> | <Statement>
<Use Declaration> ::= "use" <Import> {"," <Import>} ";"
<Import> ::= <Dotted Name> [<Import List>] | "module" <Dotted Name> [<Import List>] ["in" <String Literal>] | "package" <Identifier> ["in" <String Literal>]
<Import List> ::= "(" ("*" | <Imported Name> {"," <Imported Name>}) ")"
<Imported Name> ::= <Identifier> ["as" <Identifier>]
```