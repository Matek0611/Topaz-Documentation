---
description: Registers are typed scratch values that exist only inside an assembly block or function.
icon: material/memory
tags:
    - Language Reference
    - Assembly
---

# Registers

Registers are typed scratch values that exist only inside an assembly block or function. There are three register **files**: general (integers), floating point, and object.

## Register names

| Name | File | Holds |
|---|---|---|
| `w0` .. `w30` | general | `Integer`, arithmetic wraps at 32 bits |
| `x0` .. `x30` | general | `LongInteger`, arithmetic wraps at 64 bits |
| `s0` .. `s31` | float | `Single` |
| `d0` .. `d31` | float | `Double` |
| `v0.4s`, `v0.4i`, `v0.2d`, `v0.2l`, `v0.8h`, `v0.16b` | float | 2 to 16 [vector lanes](instructions/vectors.md) |
| `o0` .. `o30` | object | any other value, keeping its run-time type |
| `wzr`, `xzr` | | always zero, cannot be written |

```bnf
<Register> ::= <Integer Register> | <Float Register> | <Object Register>
<Integer Register> ::= "w" <Number> | "x" <Number> | "wzr" | "xzr"
<Float Register> ::= "s" <Number> | "d" <Number>
<Object Register> ::= "o" <Number>
<Vector Register> ::= "v" <Number> "." ("4s" | "4i" | "2d" | "2l" | "8h" | "16b")
```

## Rules

### Write before read

Every register must be written on **every path** that reaches a read. Function parameters count as written.

### Widths do not mix

`wN` and `xN` cannot appear in the same instruction, and neither can `sN` and `dN`. Use [`cvt`](instructions/data.md#cvt) to move a value between widths.

```topaz
var Result64: LongInteger := 0;
asm
    mov     w0, #1000000
    cvt     x0, w0              // widen to 64 bits
    mul     x0, x0, x0
    str     x0, [Result64]
end;
PrintLine(Result64);
```

```text
1000000000000
```

### Same number, same register

`w1` and `x1` are two views of register number 1 in one file. Writing one replaces the value, and reading it with the other width is [error TL1066](errors.md):

```topaz
asm
    mov     w1, #1
    mov     x1, #1
    add     w2, w1, w1          // error: w1 now holds an x value
end;
```

The same applies to `s`, `d`, and `v` registers that share a number.

### Object registers

`o` registers hold strings, arrays, maps, records, components, functions, and tasks. Instructions such as `add` apply the Topaz operator to the values, so `add` on two strings concatenates them.

```topaz
var Name: String := 'World';
var Greeting: String := '';
asm
    ldr     o0, [Name]
    mov     o1, 'Hello, '
    add     o2, o1, o0
    str     o2, [Greeting]
end;
PrintLine(Greeting);
```

```text
Hello, World
```

## See also

- [Operands](operands.md)
