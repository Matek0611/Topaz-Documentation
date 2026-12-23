---
description: Integer arithmetic on 32-bit and 64-bit registers.
icon: material/calculator
tags:
    - Language Reference
    - Assembly
---

# Integer Arithmetic

Arithmetic on `w` (32-bit) and `x` (64-bit) registers. Results wrap around on overflow.

## Syntax

```text
add  rd, rn, operand      rd = rn + operand
sub  rd, rn, operand      rd = rn - operand
mul  rd, rn, operand      rd = rn * operand
sdiv rd, rn, operand      signed quotient, rounded toward zero
udiv rd, rn, operand      unsigned quotient
srem rd, rn, operand      signed remainder
urem rd, rn, operand      unsigned remainder
smin rd, rn, operand      signed minimum
smax rd, rn, operand      signed maximum
umin rd, rn, operand      unsigned minimum
umax rd, rn, operand      unsigned maximum
neg  rd, rn               rd = -rn
abs  rd, rn               absolute value
sgn  rd, rn               1, 0, or -1
inc  rd                   rd = rd + 1
dec  rd                   rd = rd - 1
```

## Wrapping

```topaz
@Assembly
function Next(a: Integer): Integer;
    add     w0, w0, #1
end;
PrintLine(Next(2147483647));
```

```text
-2147483648
```

## Division

`sdiv` truncates toward zero, and `srem` takes the sign of the dividend. Integer division by zero raises `EDivByZero`, which you can catch with [`try ... except`](../../lexical-structure/exceptions.md).

```topaz
@Assembly
function Quotient(a: Integer, b: Integer): Integer;
    sdiv    w0, w0, w1
end;

@Assembly
function Remainder(a: Integer, b: Integer): Integer;
    srem    w0, w0, w1
end;

PrintLine(Quotient(-7, 2));
PrintLine(Remainder(-7, 2));
try
    PrintLine(Quotient(1, 0));
except
    PrintLine(exception.&Message);
end;
```

```text
-3
-1
EDivByZero: Division by zero
```

## Signed and unsigned

The `u` instructions read the same bits as a non-negative number. `-1` as an unsigned 32-bit value is 4294967295:

```topaz
var r: Integer := 0;
asm
    mov     w0, #-1
    udiv    w0, w0, #2
    str     w0, [r]
end;
PrintLine(r);
```

```text
2147483647
```

## More examples

### Widen before multiplying

The product of many numbers outgrows 32 bits quickly, so the loop works in 64-bit `x` registers. Registers of different widths do not mix, so `cvt` widens the argument first.

```topaz
@Assembly
function Factorial(n: Integer): LongInteger;
    cvt     x2, w0            // x2 = n as 64-bit
    mov     x1, #1            // running product
  again:
    cbz     w0, done
    mul     x1, x1, x2
    dec     w0                // counter
    dec     x2                // next factor
    b       again
  done:
    mov     x0, x1            // result register for LongInteger is x0
end;

PrintLine(Factorial(15));
```

```text
1307674368000
```

### Clamp a value into a range

Branch-free: raise to the lower bound, then cap at the upper bound.

```topaz
@Assembly
function Clamp(v: Integer, lo: Integer, hi: Integer): Integer;
    smax    w0, w0, w1
    smin    w0, w0, w2
end;

PrintLine(Clamp(15, 0, 10));
PrintLine(Clamp(-3, 0, 10));
PrintLine(Clamp(5, 0, 10));
```

```text
10
0
5
```

