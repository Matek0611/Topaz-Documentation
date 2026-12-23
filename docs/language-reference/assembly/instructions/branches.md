---
description: Labels, comparisons and jumps that control the flow of an assembly block.
icon: material/source-branch
tags:
    - Language Reference
    - Assembly
---

# Comparison and Branches

Control flow. A **label** is a name followed by `:`. Branches jump to it.

## cmp and fcmp

Compare a register with a register or constant. Use `cmp` for integers and `fcmp` for floating point.

```text
cmp  rn, operand
fcmp rn, operand
```

!!! important
    The result of a comparison is not kept. `b.cond` and `csel` must follow `cmp` **directly**. Several of them may follow one `cmp`, but any other instruction, or a label that is a jump target, discards the result.

## Condition codes

| Code | Meaning | Comparison |
|---|---|---|
| `eq`, `ne` | equal, not equal | any |
| `lt`, `le`, `gt`, `ge` | less, less or equal, greater, greater or equal | signed |
| `lo`, `ls`, `hi`, `hs` | lower, lower or same, higher, higher or same | unsigned |

## b and b.cond

```text
b      label              always jump
b.cond label              jump when the condition holds
```

## cbz and cbnz

Jump when a register is zero or not zero. No `cmp` is needed.

```text
cbz  rn, label
cbnz rn, label
```

## Examples

### Count down

```topaz
var Product: Integer := 0;
asm
    mov     w0, #5
    mov     w1, #1
  again:
    mul     w1, w1, w0
    dec     w0
    cbnz    w0, again
    str     w1, [Product]
end;
PrintLine(Product);
```

```text
120
```

### Three-way branch

```topaz
@Assembly
function Sign(n: Integer): String;
    cmp     w0, #0
    b.lt    negative
    b.eq    zero
    mov     o0, 'positive'
    ret
  negative:
    mov     o0, 'negative'
    ret
  zero:
    mov     o0, 'zero'
end;

PrintLine(Sign(-5));
PrintLine(Sign(0));
PrintLine(Sign(7));
```

```text
negative
zero
positive
```

### Greatest common divisor

Euclid's algorithm. Repeat `a, b = b, a mod b` until `b` is zero.

```topaz
@Assembly
function Gcd(a: Integer, b: Integer): Integer;
  again:
    cbz     w1, done
    srem    w2, w0, w1
    mov     w0, w1
    mov     w1, w2
    b       again
  done:
end;

PrintLine(Gcd(48, 18));
PrintLine(Gcd(17, 5));
```

```text
6
1
```

Parameters arrive in `w0` and `w1`, and the result is whatever is left in `w0` when the function ends. `w2` is written by `srem` before it is read, so the assembler accepts the loop.

### Sum an array

An array parameter arrives in the object register `o0`. `len` reads its length and `[o0, w3]` reads the element at index `w3`.

```topaz
@Assembly
function Sum(Items: array of Integer): Integer;
    len     w1, o0            // length
    mov     w2, #0            // total
    mov     w3, #0            // index
  again:
    cmp     w3, w1
    b.ge    done
    ldr     w4, [o0, w3]
    add     w2, w2, w4
    inc     w3
    b       again
  done:
    mov     w0, w2
end;

PrintLine(Sum([3, 4, 5, 6]));
PrintLine(Sum([]));
```

```text
18
0
```

Reading past the end is checked and raises an error, so a wrong bound cannot silently read other memory.


## See also

- [csel](data.md#csel)
- [Loop shapes and speed](../performance.md#how-jumps-are-lowered)
