---
icon: material/vector-line
tags:
    - Language Reference
    - Assembly
---

# Vector Instructions

Vector registers group several lanes so one instruction processes them all.

!!! info "No hardware SIMD yet"
    Vector instructions are lowered to **one operation per lane**. They make code shorter, not automatically faster.

## Arrangements

| Register | Lanes | Lane type |
|---|---|---|
| `vN.4i` | 4 | `Integer` |
| `vN.4s` | 4 | `Single` |
| `vN.2d` | 2 | `Double` |
| `vN.2l` | 2 | `LongInteger` |

All vector operands of an instruction must have the same arrangement.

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
