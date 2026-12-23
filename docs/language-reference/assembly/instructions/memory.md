---
description: Bulk instructions that work on many array elements at once.
icon: material/content-copy
tags:
    - Language Reference
    - Assembly
---

# Memory Blocks

Work on many array elements with one instruction. Each is lowered to an ordinary loop with the usual bounds checks.

## len

Reads the number of elements of an array or map.

```text
len rd, [m]
len rd, os
```

`rd` is a `w` or `x` register.

## cpy

Copies the first `wn` elements of one array to another. The source is read completely before writing, so copying an array onto itself is safe.

```text
cpy od, os, wn
```

## set

Fills the first `wn` elements of an array with a value.

```text
set od, rn, wn
```

## Example

```topaz
var Source: array of Integer := [1, 2, 3, 4, 5];
var Target: array of Integer := [0, 0, 0, 0, 0];
asm
    ldr     o0, [Source]
    ldr     o1, [Target]
    mov     w0, #3
    cpy     o1, o0, w0          // copy 3 elements
    mov     w1, #9
    mov     w2, #2
    set     o0, w1, w2          // fill 2 elements with 9
end;
PrintLine(Source);
PrintLine(Target);
```

```text
[9, 9, 3, 4, 5]
[1, 2, 3, 0, 0]
```

Neither instruction resizes an array. The destination must already be long enough.
