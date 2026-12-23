---
description: Mathematical constants and the predicates for special values.
tags:
    - Standard Library
    - Core Library
    - Math
---



# Constants

`Core.Math` exports these constants as `Double` values. Import the names you need and use the associated predicates for nonfinite values. In particular, use `IsNaN` to check for NaN rather than comparing a value with `NaN`.

```topaz
use Core.Math(PI, TAU, NaN, IsNaN);

PrintLine(TAU = 2 * PI);
PrintLine(IsNaN(NaN));
```

Both lines print `true`. The constants are stored at `Double` precision, even when a formula in this reference specifies the exact mathematical value.

## `PI`

The mathematical constant $\pi=3.14159...$, to available precision. It is the ratio of a circle's circumference to its diameter. 

## `E`

The mathematical constant $e=\lim\limits_{n\to\infty}\left(1+\frac{1}{n}\right)^n=2.71828...$, to available precision. It is the base of the natural logarithm and exponential function.

## `PHI` and `GOLDEN_RATIO`

The mathematical constant $\varphi=\frac{1+\sqrt{5}}{2}=1.61803...$, to available precision. It denotes the golden ratio and satisfies the quadratic equation $\varphi^2=\varphi+1$.

## `TAU`

The mathematical constant $\tau=2\pi=6.28318...$, to available precision. It is the ratio of a circle's circumference to its radius. 

## `SILVER_RATIO`

The mathematical constant $\sigma=1+\sqrt{2}=2.41421...$, to available precision. It is the positive solution of the equation $x^2=2x+1$.

## `SQRT2`

The Pythagoras' constant approximately equal to $\sqrt{2}=1.41421...$, to available precision. 

## `SQRT3`

The constant approximately equal to $\sqrt{3}=1.73205...$, to available precision. 

## `SQRT5`

The constant approximately equal to $\sqrt{5}=2.23606...$, to available precision. 

## `NaN`

The constant, standing for *Not a Number*, is a particular value of a  floating-point number data type which is undefined as a number, such as the result of $\frac{\infty}{\infty}$ or $\frac{0}{0}$.

## `INFINITY`

The floating-point constant representing mathematical infinity $\infty$, which can be obtained, e.g., by $\frac{1}{0}$.

## `NEGATIVE_INFINITY`

The floating-point constant representing mathematical negative infinity $-\infty$, which can be obtained, e.g., by $\frac{-1}{0}$.


## Summary

All constants are `Double` values. `PrintLine` shows up to 15 significant digits, but the stored value is the full `Double`.

| Constant | Value (as printed) | Meaning |
|---|---|---|
| `PI` | `3.14159265358979` | Circumference divided by diameter |
| `E` | `2.71828182845905` | Base of the natural logarithm |
| `PHI` | `1.61803398874989` | Golden ratio. `GOLDEN_RATIO` is the same value. |
| `TAU` | `6.28318530717959` | `2 * PI`, one full turn in radians |
| `SILVER_RATIO` | `2.41421356237309` | `1 + SQRT2` |
| `SQRT2` | `1.4142135623731` | Square root of 2 |
| `SQRT3` | `1.73205080756888` | Square root of 3 |
| `SQRT5` | `2.23606797749979` | Square root of 5 |
| `NaN` | `Nan` | Not a number |
| `INFINITY` | `+Inf` | Positive infinity |
| `NEGATIVE_INFINITY` | `-Inf` | Negative infinity |

```topaz
use Core.Math(PI, E, TAU, PHI, GOLDEN_RATIO, SQRT2);

PrintLine(PI);
PrintLine(E);
PrintLine(TAU);
PrintLine(GOLDEN_RATIO = PHI);
PrintLine(SQRT2);
```

```text
3.14159265358979
2.71828182845905
6.28318530717959
true
1.4142135623731
```

## Using the constants

### Convert between degrees and radians

Trigonometric functions take radians. Use `DegToRad` and `RadToDeg` rather than multiplying by hand.

```topaz
use Core.Math(PI, DegToRad, RadToDeg);

PrintLine(RadToDeg(PI));
PrintLine(DegToRad(180.0) = PI);
```

```text
180
true
```

### Compare with a tolerance

Floating-point results carry rounding error, so identities hold only approximately. Compare the difference with a small tolerance instead of using `=`.

```topaz
use Core.Math(PHI, FAbs);

PrintLine(FAbs(PHI * PHI - PHI - 1.0) < 1.0e-12);
```

```text
true
```

## Not a number and infinity

Dividing by zero does not raise an error for `Double` values. It produces an infinity or `NaN`:

```topaz
use Core.Math(NaN, INFINITY, NEGATIVE_INFINITY, IsNaN, IsInfinite, IsFinite);

PrintLine(1.0 / 0.0);
PrintLine(-1.0 / 0.0);
PrintLine(IsNaN(0.0 / 0.0));
PrintLine(INFINITY > 1.0e300);
PrintLine(INFINITY - INFINITY);
```

```text
+Inf
-Inf
true
true
Nan
```

`NaN` is not equal to anything, **including itself**, so `X = NaN` is always `false`. Use the predicates:

| Function | `true` for |
|---|---|
| `IsNaN(X)` | `NaN` only |
| `IsInfinite(X)` | `INFINITY` and `NEGATIVE_INFINITY` |
| `IsFinite(X)` | Every other number |

```topaz
use Core.Math(NaN, INFINITY, IsNaN, IsInfinite, IsFinite);

PrintLine(NaN = NaN);
PrintLine(IsNaN(NaN));
PrintLine(IsInfinite(INFINITY));
PrintLine(IsFinite(INFINITY));
PrintLine(IsFinite(1.0));
```

```text
false
true
true
false
true
```

!!! tip
    Check `IsFinite` on a result that came from division or from user input before you use it. A single `NaN` spreads through later arithmetic and every comparison with it is false.

## See also

- [Math functions](math-functions.md)
- [Floating-point numbers](../../../language-reference/inbuilt-types/floating-point-numbers.md)
- [Bytes and Decimal](bytes-and-decimal.md) for exact decimal arithmetic
