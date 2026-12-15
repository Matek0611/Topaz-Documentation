---
icon: material/source-branch
tags:
    - Language Reference
    - Assembly
---

# Comparison and Branches

Control flow. A **label** is a name followed by `:`; branches jump to it.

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

## See also

- [csel](data.md#csel)
- [Loop shapes and speed](../performance.md#how-jumps-are-lowered)
