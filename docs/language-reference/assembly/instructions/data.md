---
description: Instructions that move values between registers, variables and the private stack.
icon: material/swap-horizontal
tags:
    - Language Reference
    - Assembly
---

# Data and Conversion

Instructions that move values between registers, variables, and the private stack.

## nop

Does nothing.

```text
nop
```

## mov

Copies a register or constant into a register.

```text
mov rd, operand
```

## ldr

Loads a variable, field, or element into a register.

```text
ldr rd, [m]
```

## str

Stores a register into a variable, field, or element. Note that the **source comes first**.

```text
str rn, [m]
```

```topaz
var Price: Integer := 40;
asm
    ldr     w0, [Price]
    mov     w1, #2
    add     w0, w0, w1
    str     w0, [Price]
end;
PrintLine(Price);
```

```text
42
```

## push and pop

Save and restore registers on a stack that is private to the block.

```text
push rn
pop  rd
```

- `pop` must use the same type that was pushed.
- The stack must be empty at `ret` and at `end`.
- Paths that meet must have the same stack depth and types.

```topaz
var r: Integer := 0;
asm
    mov     w0, #3
    mov     w1, #4
    push    w0
    push    w1
    pop     w0                  // 4
    pop     w1                  // 3
    mul     w0, w0, #10
    add     w0, w0, w1
    str     w0, [r]
end;
PrintLine(r);
```

```text
43
```

## csel

Selects one of two registers by the result of the preceding comparison.

```text
csel rd, rn, rm, cond
```

`rd` becomes `rn` when `cond` holds, otherwise `rm`. It must follow [`cmp` or `fcmp`](branches.md#cmp-and-fcmp) directly. See the [condition codes](branches.md#condition-codes).

## cvt

Converts between register types.

```text
cvt rd, rn
```

| Destination | Result |
|---|---|
| `w` | `Integer(rn)`. The fraction of a floating point value is dropped |
| `x` | `LongInteger(rn)` |
| `s`, `d`, `o` | The value of `rn` |

```topaz
var Whole: Integer := 0;
asm
    mov     d0, #-2.5
    cvt     w0, d0
    str     w0, [Whole]
end;
PrintLine(Whole);
```

```text
-2
```

## cvts

Converts any register to a string.

```text
cvts od, rn
```

## cast

Calls any Topaz type as a conversion.

```text
cast rd, TypeName, rn
```

```topaz
var Letter: String := '';
asm
    mov     w0, #65
    cast    o0, Char, w0
    cast    o1, String, w0
    add     o0, o0, o1
    str     o0, [Letter]
end;
PrintLine(Letter);
```

```text
A65
```
