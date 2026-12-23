---
description: Instructions that produce values from a generator and wait for tasks.
icon: material/timer-sand
tags:
    - Language Reference
    - Assembly
---

# Tasks and Generators

Produce values from a generator and wait for [tasks](../../inbuilt-types/tasks.md).

## yield

Produces the value of a register. Allowed only in a generator, either an `@Assembly generator` or an inline block inside one.

```text
yield rn
```

```topaz
generator Squares(n: Integer): Integer;
    var i: Integer := 0;
    while i < n do begin
        var v: Integer := i;
        asm
            ldr     w0, [v]
            mul     w0, w0, w0
            yield   w0
        end;
        i := i + 1;
    end;
end;

for var s in Squares(4) do PrintLine(s);
```

```text
0
1
4
9
```

## wait

Waits for a task held in an `o` register.

```text
wait on                   wait, discard the result
wait rd, on               wait, store the result in rd
```

Calling an `@Async` function with [`bl`](calls.md#bl) returns its task.

```topaz
@Async
function Doubled(n: Integer): Integer;
    Result := n * 2;
end;

var r: Integer := 0;
asm
    mov     w0, #21
    bl      o0, Doubled, w0
    wait    w1, o0
    str     w1, [r]
end;
PrintLine(r);
```

```text
42
```

## Example: a countdown generator

A generator produces a sequence one value at a time. Each `yield` hands a value to the `for` loop and pauses until the loop asks for the next one.

```topaz
@Assembly
generator Countdown(n: Integer): Integer;
  again:
    cbz     w0, done
    yield   w0
    dec     w0
    b       again
  done:
end;

for var X in Countdown(3) do
  PrintLine(X);
```

```text
3
2
1
```

