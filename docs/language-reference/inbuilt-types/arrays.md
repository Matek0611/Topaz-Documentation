---
icon: material/view-list-outline
tags:
    - Build-in Type
    - Language Reference
---

# Arrays

Arrays are dynamically sized collection values with a declared element type:

```topaz
var Numbers: array of Integer := [1, 2, 3];
var Names: array of String := ['Jan', 'Zofia'];
```

A user type may alias an array:

```topaz
type LongValues = array of LongInteger;
var Values: LongValues := [10, 20, 30];
```

Array literals use square brackets. Indexing starts at `0`. Negative indexes count back from the end, so `-1` is the last element of a nonempty array.

```topaz
var Numbers := [3, 1, 2];
var First := Numbers[0];
var Last := Numbers[-1];
var Sorted := Numbers.Sorted();
PrintLine(First, ' ', Last, ' ', Sorted[0]);
```

An array declaration names its element type after `of`. To declare nested arrays, give the inner array type a name first and use that name as the outer element type.

## Keep arrival order and provide a sorted view

Use `Add` when you want to modify an array and `Sorted()` when you want an ordered copy. This example keeps the order in which IDs arrived, even after displaying the smallest ID.

```topaz
var Arrivals: array of Integer;
Arrivals.Add(30);
Arrivals.Add(10);
Arrivals.Add(20);

var Ordered := Arrivals.Sorted();
PrintLine(Arrivals[0]);
PrintLine(Ordered[0]);
PrintLine(Arrivals.Size());
```

The results are `30`, `10`, and `3`. Use `Size()` before accessing the last element when the array might be empty. If entries need stable names rather than positional indexes, use a [map](maps.md).

Array methods such as `Filter()` run immediately. Call `Items.Stream()` first to defer work until a terminal operation like `ToArray()` or `Count()`. The stream is single-use, but the array remains available. See [Start a stream from an existing array](../../standard-library/core-library/data-and-collections/sequences.md#start-a-stream-from-an-existing-array) for a complete example.

## Syntax

```bnf
<Array Type> ::= "array" "of" <Type Name>
<Array Type Alias> ::= "type" <Identifier> "=" <Array Type> ";"
<Array Literal> ::= "[" [<Expression> ["," <Expression>]*] "]"
<Array Index> ::= <Expression> "[" <Expression> "]"
```
