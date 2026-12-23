---
description: Numbers in Topaz come in fixed-width integer, floating point and exact decimal forms.
icon: material/calculator
tags:
    - Standard Library
    - Core Library
    - Math
---

# Math and Computing

Numbers in Topaz come in fixed-width integer, floating point and exact decimal forms. This section covers the functions and constants for working with them, buffers of raw bytes and data parallel kernels.

## Reference

| Page | Module | Use it to |
|---|---|---|
| [Math functions](math-functions.md) | `Core.Math` | Round, take roots and powers, use trigonometry, clamp values and compute a greatest common divisor. |
| [Math constants](math-constants.md) | `Core.Math` | Use `Pi`, `E`, `NaN` and infinity, and test for them. |
| [Bytes and Decimal](bytes-and-decimal.md) | `Core.Types` | Hold binary data in a resizable buffer, and calculate with exact decimal values and a chosen rounding rule. |
| [GPU compute](gpu.md) | `Core.GPU` | Run vector and matrix operations and `@Kernel` functions on the GPU, with a fallback on the CPU. |

## Choose a number type

| You need | Use |
|---|---|
| Counting, indexes and sizes | `Integer` or `LongInteger`. |
| Measurements and scientific values | `Double`. It is fast but not exact for decimal fractions. |
| Money | `Currency` for four decimal places, or `Decimal` when you need more digits or a rounding rule. |
| Raw binary data | `Bytes`. |

```topaz
use Core.Math(Floor, Ceiling, GCD);

PrintLine(Floor(-2.5));
PrintLine(Ceiling(2.1));
PrintLine(GCD([48, 18]));
```

```text
-3
3
6
```

## See also

- [Signed integers](../../../language-reference/inbuilt-types/signed-integers.md), [unsigned integers](../../../language-reference/inbuilt-types/unsigned-integers.md) and [floating point numbers](../../../language-reference/inbuilt-types/floating-point-numbers.md).
