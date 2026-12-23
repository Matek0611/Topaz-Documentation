---
description: Call Topaz or assembly functions, call methods, and create objects.
icon: material/phone-forward
tags:
    - Language Reference
    - Assembly
---

# Calls and Objects

Call Topaz or assembly functions, call methods, and create objects.

## bl

Calls a function or method by name.

```text
bl name, args...
bl rd, name, args...
bl os.Method, args...
bl rd, os.Method, args...
```

Arguments are registers. A method call needs its target in an `o` register.

```topaz
function Twice(v: Integer): Integer;
    Result := v * 2;
end;

var List: array of Integer := [7];
asm
    mov     w0, #21
    bl      w1, Twice, w0
    ldr     o0, [List]
    bl      o0.Add, w1
    bl      PrintLine, w1
end;
PrintLine(List);
```

```text
42
[7, 42]
```

## blr

Calls a function value held in an `o` register.

```text
blr on
blr on, args...
blr rd, on, args...
```

!!! note
    When the second operand is an `o` register, the first operand is read as the destination. So `blr o0, o1` calls `o1` and stores the result in `o0`.

```topaz
function Triple(v: Integer): Integer;
    Result := v * 3;
end;

var Operation: auto := Triple;
var r: Integer := 0;
asm
    ldr     o0, [Operation]
    mov     w0, #4
    blr     w1, o0, w0
    str     w1, [r]
end;
PrintLine(r);
```

```text
12
```

## ret

Returns from an [assembly function](../blocks-and-functions.md#assembly-functions). Not allowed in an inline block.

```text
ret
```

## new

Creates an object by calling `TypeName.Create(args...)`.

```text
new od, TypeName, args...
```

The type must declare a `Create` constructor.

```topaz
type TBox = component
    public var Value: Integer;

    public constructor Create();
        Self.Value := 1;
    end;

    public method Put(V: Integer);
        Self.Value := V;
    end;
end;

var Box: auto := nil;
asm
    new     o0, TBox
    mov     w0, #7
    bl      o0.Put, w0
    str     o0, [Box]
end;
PrintLine(Box.Value);
```

```text
7
```
