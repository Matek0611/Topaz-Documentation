---
icon: material/ampersand
tags:
    - Operations
    - Language Reference
---

# Logical

The logical operators are `and`, `or`, `xor`, and `not`.

```topaz
var A := true and false;
var B := true or false;
var C := not false;
var D := true xor false;
```

With a Boolean left operand, `false and Right` and `true or Right` do not evaluate `Right`. `xor` evaluates both operands and is true when exactly one is true. The same spellings perform [bitwise operations](bitwise.md) on integers.

`Left ?? Right` is nil coalescing. If `Left` is not nil, the expression returns it without evaluating `Right`. Otherwise it evaluates and returns `Right`. It does not catch errors from evaluating `Left`.

```topaz
var Preferred := nil;
PrintLine(Preferred ?? 'default');
```

## Guard a lookup with short-circuit evaluation

Check for a map key before evaluating an expression that reads its value. With `and`, the comparison on the right only runs if the key exists.

```topaz
var Limits: map of (String, Integer);
Limits['daily'] := 10;
var Allowed := ('burst' in Limits) and (Limits['burst'] > 0);
PrintLine(Allowed);
```

This prints `false` without indexing the missing key. Writing `Limits['burst'] ?? 0` is not equivalent because the failed lookup would happen before coalescing could inspect its result. Coalescing handles nil values, not failed operations or other values such as numeric zero.

## Syntax

```bnf
<Unary Logical Operator> ::= "not"
<Binary Logical Operator> ::= "and" | "or" | "xor"
<Coalescing Expression> ::= <Expression> "??" <Expression>
```
