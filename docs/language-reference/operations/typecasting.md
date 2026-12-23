---
description: Convert a value to another type.
icon: material/cached
tags:
    - Operations
    - Language Reference
---

# Typecasting

Call the destination type with the source value to request an explicit conversion:

```topaz
var I := Integer(12.75);     // 12
var Text := String(42);     // '42'
var Number := Double('3.5'); // 3.5
```

Not every pair of source and destination types has a conversion. For example, casting an integer to `Pointer` is not supported.

## Convert input before applying a typed calculation

Convert at the boundary where text becomes a numeric value. Keep the converted value typed so subsequent operations express a numeric calculation rather than a text operation.

```topaz
function RemainingCapacity(Input: String, Capacity: Integer): Integer;
  var Reserved: Integer := Integer(Input);
  exit Capacity - Reserved;
end;

PrintLine(RemainingCapacity('12', 20));
```

The result is `8`. Conversion determines whether a value can be used as the requested type. It does not determine whether the value is valid for your application, such as whether the reservation fits within available capacity. Validate those rules separately.

## `as` and `is`

The parser recognizes `as` and `is` as binary operators, but the current runtime does not provide general-purpose casts or type tests through `Value as TypeName` or `Value is TypeName`. For ordinary conversions, use the type-call form above. The `as` separator in a [use declaration](../lexical-structure/source-files.md) renames an import and is unrelated to conversion.

## Syntax

```bnf
<Type Conversion> ::= <Type Expression> "(" <Expression> ")"
```
