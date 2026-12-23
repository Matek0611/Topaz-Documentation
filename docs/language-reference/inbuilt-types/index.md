---
description: Every type built into Topaz, with its values, operations and conversions.
icon: material/code-brackets
tags:
    - Language Reference
    - Built-in Types
---

# Built-in Types

Use the type pages for value representation, supported operations, conversion behavior, and important limits. `Auto` is dynamic storage. Leaving a variable type out instead infers it from the initializer.

| Category | Types |
|---|---|
| General and special | [Automatic Type](automatic-type.md), [Type Holder](type-holder.md), [Pointers](pointers.md), [Tasks](tasks.md) |
| Boolean and character | [Booleans](booleans.md), [Characters](characters.md) |
| Numeric | [Signed Integers](signed-integers.md), [Unsigned Integers](unsigned-integers.md), [Floating-Point Numbers](floating-point-numbers.md) |
| Text | [Strings](strings.md) |
| Collections | [Arrays](arrays.md), [Maps](maps.md), [Ranges](ranges.md) |
| Structured values | [Records and Unions](records.md), [Enums](enums.md) |

The global `String`, `Integer`, and other type conversions are described in [Typecasting](../operations/typecasting.md). For declarations and type inference, see [Declarations](../declarations/index.md).

## A quick tour

```topaz
var Count: Integer := 3;
var Ratio: Double := 0.5;
var Name: String := 'topaz';
var Flags: array of Boolean := [true, false];
var Ages := #['Ann': 31, 'Bob': 27];

PrintLine(Count, ' ', Ratio, ' ', Name);
PrintLine(Flags.Size(), ' ', Ages['Ann']);
```

```text
3 0.5 topaz
2 31
```

Pick the smallest type that holds your values, and prefer `Integer` and `Double` when you have no reason to choose another.
