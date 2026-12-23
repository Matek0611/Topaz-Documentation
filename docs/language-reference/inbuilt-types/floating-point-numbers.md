---
description: The 32-bit and 64-bit floating-point types.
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

## Precision

`Single` keeps about 7 significant digits and `Double` about 15. Neither stores `0.1` exactly, so results can differ in the last digits:

```topaz
var Narrow: Single := 0.1;
var Wide: Double := 0.1;
PrintLine(Narrow);
PrintLine(Wide);
PrintLine(Narrow = Wide);
PrintLine(0.1 + 0.2 = 0.3);
```

```text
0.1000000015
0.1
false
false
```

Compare floating point values with a tolerance, not with `=`:

```topaz
use Core.Math(FAbs);

PrintLine(FAbs(0.1 + 0.2 - 0.3) < 1e-9);
```

```text
true
```

## Rounding to an integer

`Integer(x)` drops the fraction. Use the functions from `Core.Math` for the other rules:

```topaz
use Core.Math(Ceiling, Floor, Truncate);

PrintLine(Floor(-2.5));
PrintLine(Ceiling(2.1));
PrintLine(Truncate(-2.7));
```

```text
-3
3
-2
```

## Division by zero

Floating point division by zero does not raise. It gives an infinity or `NaN`, which you test with `IsNaN`, `IsInfinite` and `IsFinite`. See [Constants](../../standard-library/core-library/math-and-computing/math-constants.md#not-a-number-and-infinity).

```topaz
PrintLine(1.0 / 0.0);
PrintLine(1.5e300 * 1.5e300);
```

```text
+Inf
+Inf
```

## Currency adds up exactly

`Currency` counts in steps of `0.0001`, so decimal amounts stay exact:

```topaz
var Total: Currency := 0.1;
Total := Total + 0.2;
PrintLine(Total = 0.3);
```

```text
true
```

Use [`Decimal`](../../standard-library/core-library/math-and-computing/bytes-and-decimal.md) when you need more digits or a rounding rule.

## Syntax

```bnf
<Fractional Type> ::= "Single" | "Double" | "Currency"
<Fractional Declaration> ::= "var" <Identifier> ":" <Fractional Type> [":=" <Expression>] ";"
```
