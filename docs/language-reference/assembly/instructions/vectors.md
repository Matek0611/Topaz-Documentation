---
description: Vector registers group several lanes so one instruction processes them all.
icon: material/vector-line
tags:
    - Language Reference
    - Assembly
---

# Vector Instructions

Vector registers group several lanes so one instruction processes them all.

!!! info "How vector instructions run"
    On x86-64, the common vector instructions compile to SSE instructions, so one instruction processes all lanes. An instruction or arrangement without a native form runs as one operation per lane. The results are the same either way.

## Arrangements

| Register | Lanes | Lane type |
|---|---|---|
| `vN.16b` | 16 | 8-bit integer |
| `vN.8h` | 8 | 16-bit integer |
| `vN.4i` | 4 | `Integer` |
| `vN.2l` | 2 | `LongInteger` |
| `vN.4s` | 4 | `Single` |
| `vN.2d` | 2 | `Double` |

Most vector operands of an instruction must have the same arrangement. Exceptions are the instructions that change the lane type, such as `scvtf`, `fcvtzs`, `sxtl` and `uxtl`, and the comparisons `fcmeq`, `fcmgt` and `fcmge`, which write integer masks.

## Syntax

```text
movi vd.T, #constant      every lane = constant
dup  vd.T, rn             every lane = scalar register
addv rd, vn.T             rd = sum of the lanes
ldr  vd.T, [array, index] load consecutive elements
str  vd.T, [array, index] store consecutive elements
```

Lane-wise arithmetic: `add sub mul fadd fsub fmul fdiv smin smax fmin fmax fmadd and orr eor`, written `op vd.T, vn.T, vm.T` (`fmadd` takes a fourth vector).

A vector load or store needs an index: a constant or a register.

## Instruction reference

### Lane-wise arithmetic and logic

| Instruction | Operation |
|---|---|
| `add`, `sub`, `mul` | Integer arithmetic. Lanes wrap around. |
| `neg`, `abs`, `mvn` | Negate, absolute value and bitwise not. |
| `and`, `orr`, `eor`, `bic` | Bitwise operations. `bic` clears the bits of the first source that are set in the second. |
| `smin`, `smax`, `umin`, `umax` | Minimum and maximum, with or without sign. |
| `lsl`, `lsr`, `asr` | Shift each lane by an immediate count. |
| `fadd`, `fsub`, `fmul`, `fdiv`, `fmin`, `fmax`, `fsqrt`, `fmadd` | Floating point arithmetic. |

### Saturating arithmetic

A saturating instruction clamps to the limits of the lane type instead of wrapping around. The `s` forms use the signed range and the `u` forms use the unsigned range.

| Instruction | Operation |
|---|---|
| `sqadd`, `sqsub` | Signed saturating add and subtract. |
| `uqadd`, `uqsub` | Unsigned saturating add and subtract. |

```topaz
var Saturated, Wrapped: Integer;

asm
    movi    v0.16b, #100
    movi    v1.16b, #100
    sqadd   v2.16b, v0.16b, v1.16b
    smov    w0, v2.16b, #3
    str     w0, [Saturated]
    add     v3.16b, v0.16b, v1.16b
    smov    w1, v3.16b, #3
    str     w1, [Wrapped]
end;

PrintLine(Saturated);
PrintLine(Wrapped);
```

```text
127
-56
```

`100 + 100` does not fit in a signed byte. The saturating add stops at `127`, and the plain add wraps around to `-56`.

### Comparison and selection

A comparison sets every bit of a lane to one when it is true and to zero otherwise, so a true lane reads as `-1`. Use `bsl` to pick lanes with that mask.

| Instruction | Operation |
|---|---|
| `cmeq`, `cmgt`, `cmge` | Equal, greater and greater or equal, compared with sign. |
| `cmhi`, `cmhs` | Greater and greater or equal, compared without sign. |
| `fcmeq`, `fcmgt`, `fcmge` | The same for floating point lanes. The destination holds integer masks. |
| `bsl vd, vn, vm` | Bit select. Takes the bits of `vn` where `vd` has ones and the bits of `vm` elsewhere. |

```topaz
var Larger: Integer;

asm
    movi    v4.4i, #5
    movi    v5.4i, #3
    cmgt    v6.4i, v4.4i, v5.4i
    bsl     v6.4i, v4.4i, v5.4i
    umov    w2, v6.4i, #2
    str     w2, [Larger]
end;

PrintLine(Larger);
```

```text
5
```

### Move data between lanes and scalars

| Instruction | Operation |
|---|---|
| `movi vd.T, #c` | Set every lane to a constant. |
| `dup vd.T, rn` | Copy a scalar into every lane. |
| `dup vd.T, vn.T, #lane` | Copy one lane into every lane. |
| `ins vd.T, #lane, rn` | Insert a scalar into one lane. |
| `umov rd, vn.T, #lane` | Read a lane without sign extension. |
| `smov rd, vn.T, #lane` | Read a lane with sign extension. |

### Rearrange lanes

| Instruction | Operation |
|---|---|
| `zip1`, `zip2` | Interleave the lower or upper halves of two vectors. |
| `uzp1`, `uzp2` | Collect the even or odd lanes of two vectors. |
| `trn1`, `trn2` | Transpose the even or odd lanes of two vectors. |
| `ext vd, vn, vm, #bytes` | Extract a vector from two vectors joined together, starting at a byte offset. |

### Reduce a vector to one value

| Instruction | Operation |
|---|---|
| `addv rd, vn.T` | Sum of the lanes. |
| `smaxv`, `sminv` | Largest and smallest lane, compared with sign. |
| `umaxv`, `uminv` | Largest and smallest lane, compared without sign. |
| `fmaxv`, `fminv` | Largest and smallest floating point lane. |

```topaz
var Largest, Smallest: Integer;

asm
    movi    v0.8h, #-3
    mov     w1, #9
    ins     v0.8h, #4, w1
    smaxv   w0, v0.8h
    sminv   w2, v0.8h
    str     w0, [Largest]
    str     w2, [Smallest]
end;

PrintLine(Largest, ' ', Smallest);
```

```text
9 -3
```

### Convert and round lanes

| Instruction | Operation |
|---|---|
| `scvtf vd.4s, vn.4i` | Integer lanes to floating point lanes. |
| `fcvtzs vd.4i, vn.4s` | Floating point lanes to integer lanes. Truncates toward zero and saturates. |
| `sxtl`, `uxtl` | Widen the lower half of a vector with or without sign extension. |
| `frintz`, `frintm`, `frintp`, `frintn` | Round toward zero, down, up or to the nearest even value. |

```topaz
var Truncated: Integer;

asm
    movi    v1.4s, #2.75
    fcvtzs  v2.4i, v1.4s
    umov    w3, v2.4i, #0
    str     w3, [Truncated]
end;

PrintLine(Truncated);
```

```text
2
```

## Example: sum an array four at a time

The loop handles full groups of four, then a scalar loop handles the rest.

```topaz
var Data: array of Integer := [];
for var i in 1..103 do Data.Add(i);
var Total: Integer := 0;

asm
    len     w2, [Data]
    and     w3, w2, #-4         // length rounded down to a multiple of 4
    movi    v0.4i, #0
    mov     w1, wzr
  vector:
    cmp     w1, w3
    b.ge    reduce
    ldr     v1.4i, [Data, w1]
    add     v0.4i, v0.4i, v1.4i
    add     w1, w1, #4
    b       vector
  reduce:
    addv    w0, v0.4i
  tail:
    cmp     w1, w2
    b.ge    done
    ldr     w4, [Data, w1]
    add     w0, w0, w4
    inc     w1
    b       tail
  done:
    str     w0, [Total]
end;

PrintLine(Total);
```

```text
5356
```
