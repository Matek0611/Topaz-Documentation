---
icon: material/decimal
tags:
    - Build-in Type
    - Language Reference
---

# Floating-Point Numbers

## `Single`

The 32-bit floating-point type.

## `Double`

The 64-bit floating-point type. Literals with a decimal point or exponent are created as `Double` unless converted to another type.

```topaz
var Ratio: Single := 1.25;
var Value: Double := 123.456;
var Scientific := 1.25e6;
```

## `Currency`

A signed 64-bit fixed-point type with four decimal places. Unlike `Single` and `Double`, it stores values in increments of `0.0001`.

## Choose the representation for a calculation

Use `Double` for general fractional calculations, especially when inputs vary widely in magnitude. Use `Single` when an interface or data format requires 32-bit floating point. Neither type can represent every decimal fraction exactly. Use `Currency` when the domain needs a fixed decimal scale of four places or fewer.

```topaz
var UnitPrice: Currency := 1.2500;
var Units := 3;
var Total: Currency := UnitPrice * Units;
PrintLine(Total);
```

This prints `3.75`. The storage scale and the display format are separate. Giving the literal four fractional digits does not make `PrintLine` pad its output to four digits.

## Syntax

```bnf
<Fractional Type> ::= "Single" | "Double" | "Currency"
<Fractional Declaration> ::= "var" <Identifier> ":" <Fractional Type> [":=" <Expression>] ";"
```
