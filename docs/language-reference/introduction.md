---
icon: material/file-document-multiple-outline
tags:
    - Language Reference
    - Introduction
---

# Introduction

Topaz is a composition-oriented language with explicit type annotations and runtime dispatch. A script can mix declarations and executable statements at the top level. Components own state and expose operations on that state. Features define operations that different components can share.

## Program structure

A Topaz source file is a sequence of declarations and statements:

```topaz
use Core.Text(Upper);

function Greet(Name: String): String;
  Result := Upper(Name);
end;

var Greeting := Greet('topaz');
PrintLine(Greeting);
```

`use Core.Text(Upper)` imports only `Upper`. `Greet` accepts a `String` and returns a `String`, and the call to `PrintLine` displays `TOPAZ`. Assigning `Result` sets the value the caller receives when the function finishes.

## Choose how to declare a value

| Form | Use it when |
|---|---|
| `var Count: Integer` | The storage type matters and you want the type's default initial value. |
| `var Count := 3` | The initializer already conveys the type. |
| `var Count: Integer := 3` | You want both an explicit storage type and an initial value. |
| `const Count := 3` | The binding should not be reassigned. An initializer is required. |
| `var Value: Auto := 3` | The same binding deliberately holds values of different runtime types. |

Use `:=` to initialize or assign a value. Use `=` to compare values or introduce a type definition. A function body can contain local declarations.

## Identifiers and names

Identifiers begin with a letter or underscore and may contain letters, digits, and underscores. Keywords and declared names are matched without regard to case. This does not make strings or string-valued map keys case-insensitive.

The special identifiers `Self`, `Result`, `VarArgs`, and `MapArgs` have language-specific meanings described in the relevant sections.

## Combine values, functions, and control flow

This script calculates the cost of ordering one, two, or three items. The price is a `Currency` value, so the calculation uses fixed-point storage. `Quantity` is declared by the loop, and the body runs once for each value from `1` through `3`.

```topaz
const UnitPrice: Currency := 2.50;

function TotalFor(Quantity: Integer): Currency;
  exit UnitPrice * Quantity;
end;

for var Quantity := 1..3 do
  PrintLine("Quantity ${Quantity}: ${TotalFor(Quantity)}");
```

The three totals are `2.5`, `5`, and `7.5`. If you require a display format with exactly two decimal places, format the value for presentation rather than changing its storage type.

## Where to go next

The examples target the Topaz 2026.1 interpreter. Start with [source files](lexical-structure/source-files.md) and [compound statements](lexical-structure/compound-statements.md) for program structure, or see [functions](composition-oriented-programming/functions.md) and [components](composition-oriented-programming/components.md) for reusable code. Package APIs are documented in the [standard library](../standard-library/index.md).

## Syntax

```bnf
<Compilation Unit> ::= {<Declaration> | <Statement>}
<Declaration> ::= <Type Declaration> | <Variable Declaration> | <Const Declaration> | <Function Declaration> | <Component Declaration>
<Statement> ::= <Expression> ";" | <Control Statement> | <Block Statement>
```

