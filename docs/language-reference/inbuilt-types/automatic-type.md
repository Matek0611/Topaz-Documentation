---
description: Slots that can hold values of different types at run time.
icon: material/auto-mode
tags:
    - Build-in Type
    - Language Reference
---

# Automatic Type

An explicitly `Auto`-typed slot can hold values of different runtime types. In contrast, omitting the type in a variable declaration lets the initializer determine its type.

```topaz
var Value: Auto := 42;
Value := 'now text';
```

`Auto` is useful for heterogeneous collections and APIs that accept values of different types. Operations on an `Auto` value still require the value it holds to support them.

```topaz
var Mixed: array of Auto := [1, 'text', true];
```

## Keep dynamic values at the input boundary

A settings map can store values of different types. Convert a field to a known type before using it in typed code. In this example, converting the configured limit to `Integer` produces `12`, and the calculation prints `13`.

```topaz
var Settings: map of (String, Auto);
Settings['limit'] := '12';
Settings['enabled'] := true;
var Limit: Integer := Integer(Settings['limit']);
PrintLine(Limit + 1);
```

`Auto` does not validate required keys or make incompatible values convertible. Check that a key exists if it is optional. Prefer a [record](records.md) or [component](../composition-oriented-programming/components.md) when all values have a known shape.

## Syntax

```bnf
<Automatic Type> ::= "Auto"
<Automatic Declaration> ::= "var" <Identifier> ":" "Auto" [":=" <Expression>] ";"
```

