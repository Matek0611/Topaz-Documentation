---
description: Arithmetic on s (Single) and d (Double) registers.
icon: material/decimal
tags:
    - Language Reference
    - Assembly
---

# Floating Point

Arithmetic on `s` (`Single`) and `d` (`Double`) registers.

## Syntax

```text
fadd  rd, rn, rm          rd = rn + rm
fsub  rd, rn, rm          rd = rn - rm
fmul  rd, rn, rm          rd = rn * rm
fdiv  rd, rn, rm          rd = rn / rm
fmin  rd, rn, rm          smaller value
fmax  rd, rn, rm          larger value
fmadd rd, rn, rm, ra      rd = rn * rm + ra
fsqrt rd, rn              square root
```

All operands are **registers**. To use a constant, `mov` it into a register first. Compare with [`fcmp`](branches.md#cmp-and-fcmp).

## Behavior to know

- `fmadd` rounds twice: once after the multiplication and once after the addition.
- `fdiv` by zero produces infinity rather than an exception.
- `fsqrt` returns its input unchanged when the input is not greater than zero, so the square root of a negative number is **not** `NaN`.

## Example

```topaz
@Assembly
function Hypotenuse(a: Double, b: Double): Double;
    fmul    d2, d0, d0
    fmadd   d2, d1, d1, d2
    fsqrt   d0, d2
end;

PrintLine(Hypotenuse(3.0, 4.0));
```

```text
5
```

## Example: length of a vector

Floating-point parameters arrive in `d` registers. This is the Pythagorean theorem.

```topaz
@Assembly
function Hypot(a: Double, b: Double): Double;
    fmul    d0, d0, d0
    fmul    d1, d1, d1
    fadd    d0, d0, d1
    fsqrt   d0, d0
end;

PrintLine(Hypot(3.0, 4.0));
```

```text
5
```

