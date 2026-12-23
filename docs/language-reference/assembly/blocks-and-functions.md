---
description: "Assembly has two forms: an inline asm block among Topaz statements, and a whole assembly function marked with @Assembly."
icon: material/function-variant
tags:
    - Language Reference
    - Assembly
---

# Blocks and Functions

Assembly has two forms: an inline **`asm` block** among Topaz statements, and a whole **assembly function** marked with `@Assembly`.

| | Inline block | Assembly function |
|---|---|---|
| Introduced by | `asm` | `@Assembly` above a `function` or `generator` |
| Input | `ldr` from `[name]` | Parameters are already in registers |
| Output | `str` to `[name]` | Register `0` of the return type's file |
| `ret` | Not allowed | Allowed |
| `yield` | Inside a generator | In a generator |
| Direct machine code | No | [Yes, if eligible](performance.md) |

## Inline blocks

```topaz
var Value: Integer := 20;
asm
    ldr     w0, [Value]
    add     w0, w0, #22
    str     w0, [Value]
end;
PrintLine(Value);
```

```text
42
```

Rules:

- Registers and labels are **private to the block**. They do not survive into the next block.
- A register must be **written before it is read** on every path.
- Jumps cannot leave the block, and `ret` is not allowed.
- The block can use any variable, parameter, or constant that is visible at that point.

## Assembly functions

Put `@Assembly` on the line above the function. The body contains only assembly and ends with `end;`.

```topaz
@Assembly
function Max(a: Integer, b: Integer): Integer;
    cmp     w0, w1
    csel    w0, w0, w1, gt
end;

PrintLine(Max(3, 9));
```

```text
9
```

### Passing arguments

Arguments are numbered **from 0 within each register file**, from left to right. The parameter type selects the file:

| Parameter type | Register |
|---|---|
| `Integer`, `SmallInteger`, `ShortInteger`, `Byte`, `Word` | `w` |
| `LongInteger` | `x` |
| `Single` | `s` |
| `Double` | `d` |
| anything else (`String`, arrays, records, components, ...) | `o` |

`w` and `x` share one numbering, as do `s` and `d`. In the next function `count` is `w0`, `scale` is `d0`, and `text` is `o0`:

```topaz
@Assembly
function Describe(count: Integer, scale: Double, text: String): String;
    cvts    o1, w0
    cvts    o2, d0
    add     o0, o0, o1
    add     o0, o0, o2
end;

PrintLine(Describe(3, 2.5, 'n='));
```

```text
n=32.5
```

### Returning a value

The result is register `0` of the file that matches the return type. You can leave with `ret`, or let execution reach `end`. Either way, that register must have been written on every path that gets there.

### Recursion

An assembly function can call itself or any other function with [`bl`](instructions/calls.md):

```topaz
@Assembly
function Factorial(n: Integer): Integer;
    cmp     w0, #1
    b.gt    recurse
    mov     w0, #1
    ret
  recurse:
    sub     w1, w0, #1
    bl      w2, Factorial, w1
    mul     w0, w0, w2
end;

PrintLine(Factorial(6));
```

```text
720
```

## Generators and async functions

`@Assembly` also works on [generators](../composition-oriented-programming/functions.md#generators) and [`@Async`](../concurrency/async-functions.md) functions.

```topaz
@Assembly
generator Count(n: Integer): Integer;
    mov     w1, wzr
  loop:
    cmp     w1, w0
    b.ge    done
    yield   w1
    inc     w1
    b       loop
  done:
    ret
end;

@Async
@Assembly
function Doubled(n: Integer): Integer;
    add     w0, w0, w0
end;

for var v in Count(3) do PrintLine(v);
PrintLine(Doubled(8).Wait());
```

```text
0
1
2
16
```

## See also

- [Registers](registers.md)
- [Tasks and generators](instructions/tasks.md)
