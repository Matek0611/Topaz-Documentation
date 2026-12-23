---
description: Sum an array with an inline assembly block, then write a complete assembly function.
icon: material/rocket-launch
tags:
    - Language Reference
    - Assembly
---

# Quick Start

In this guide you sum an array with an inline `asm` block, then turn a calculation into an assembly function. You need only a `topaz` interpreter. Save each example to a `.tpz` file and run `topaz file.tpz`.

## Step 1: Declare the values

Assembly registers are private. Values go in and out through ordinary Topaz variables, written in square brackets.

```topaz
var data: array of Integer := [1, 2, 3];
var total: Integer := 0;
```

## Step 2: Write the block

```topaz
var data: array of Integer := [1, 2, 3];
var total: Integer := 0;

asm
    len     w2, [data]          // w2 = number of elements
    mov     w0, wzr             // w0 = sum
    mov     w1, wzr             // w1 = index
  loop:
    cmp     w1, w2
    b.ge    done                // leave when index >= length
    ldr     w3, [data, w1]      // w3 = data[w1]
    add     w0, w0, w3
    add     w1, w1, #1
    b       loop
  done:
    str     w0, [total]         // copy the result out
end;

PrintLine(total);
```

```text
6
```

What happens here:

- `len`, `ldr`, and `str` are the bridge to Topaz data.
- `cmp` sets the condition, and the `b.ge` **directly after it** uses it.
- `wzr` is a register that always reads as zero.

## Step 3: Make it a function

With `@Assembly`, the whole body is assembly. Parameters arrive in registers, so no `ldr` or `str` is needed.

```topaz
@Assembly
function Add3(a: Integer, b: Integer, c: Integer): Integer;
    add     w0, w0, w1          // a, b, c are w0, w1, w2
    add     w0, w0, w2
    ret
end;

PrintLine(Add3(1, 2, 3));
```

```text
6
```

## Step 4: Read an error

The assembler checks your code before the program runs. Reading a register that was never written is an error:

```topaz
asm
    add     w0, w1, w2
end;
```

Running it reports `Error TL1065: "w1" is read before it is written on every path.` See the [error reference](errors.md) for every message.

## Next steps

- [Blocks and functions](blocks-and-functions.md)
- [Instruction reference](instructions/index.md)
- [Performance](performance.md)
