---
description: Use ?? to supply a value when an expression evaluates to nil.
icon: material/help-circle-outline
tags:
    - Operations
    - Language Reference
---

# Nil Operators

Use `??` to supply a value when an expression evaluates to `nil`. Do not use it to catch errors or to replace values such as `0`, `false`, or an empty string. The single `?` is recognized by the parser, but it does not provide safe member access in the current bytecode interpreter.

## `Left ?? Right`: choose a fallback

1. Evaluate `Left` once.
2. If its result is not `nil`, return that result without evaluating `Right`.
3. Otherwise, evaluate and return `Right`.

The result is a value from one of the operands, not a Boolean test. A fallback can be a function call, so the short-circuit matters when computing it is expensive or causes a side effect.

```topaz
var Calls := 0;
function DefaultCity(): String;
  Calls += 1;
  Result := 'Lublin';
end;

var Preferred: auto := 'Siedlce';
PrintLine(Preferred ?? DefaultCity());
PrintLine(Calls);
Preferred := nil;
PrintLine(Preferred ?? DefaultCity());
PrintLine(Calls);
```

```text
Siedlce
0
Lublin
1
```

`??` binds less tightly than `+` and more tightly than `=`. Thus `Text ?? DefaultText = Expected` compares the coalesced value with `Expected`. Add parentheses when mixing operators to make the intent clear. A chain such as `First ?? Second ?? Default` tries values from left to right and stops at the first non-nil result.

## `?`: parsed marker, not safe navigation

The lexer recognizes `?` separately from `??`. The parser records a postfix nil-condition marker, including in an expression such as `Person?.Name`. The current bytecode emitter does not make that marker skip the lookup when `Person` is nil. For example, a lookup like `(Person?.Name) ?? 'Unknown'` can raise a missing-member error **before** `??` has a value to inspect. Do not rely on `?` to guard an index or method call either.

Use an `if` statement to guard a possibly nil receiver. For a map, guard a possibly missing key with `in` before indexing. A missing key is different from a present key whose value is nil.

```topaz
var Address := #['city': 'Łuków'];
var City := 'Unknown';
if 'city' in Address then
  City := Address['city'] ?? City;
PrintLine(City);
```

The output is `Łuków`. If `city` is missing, the lookup is skipped. If the key is present but its value is `nil`, `??` keeps the default.

## Syntax

```bnf
<Nil Coalescing> ::= <Operand> {"??" <Operand>}
<Nil Marker> ::= <Operand> "?"
```
