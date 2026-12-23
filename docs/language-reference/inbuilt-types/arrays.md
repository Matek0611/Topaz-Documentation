---
description: Create, index and change dynamically sized arrays.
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

## Member reference

### Change an array in place

| Member | Effect |
|---|---|
| `Add(Value)` | Appends a value. |
| `Insert(Index, Value)` | Inserts a value before `Index` and shifts the rest up. |
| `Remove(Index)` | Removes one element. A negative index counts from the end. |
| `Delete(Index, Count)` | Removes `Count` elements starting at `Index`. |
| `Resize(Size)` | Sets the length. New elements get the type's default value. |
| `Fill(Value[, First, Last])` | Sets every element, or the elements from `First` to `Last` inclusive. Negative indexes count from the end. |
| `Clear()` | Removes every element. |

```topaz
var Items: array of Integer;

Items.Resize(4);
PrintLine(Items);
Items.Fill(3);
PrintLine(Items);
Items.Fill(7, 1, -2);       // indexes 1 through the second-to-last
PrintLine(Items);
Items.Insert(2, 9);
PrintLine(Items);
Items.Add(11);
Items.Remove(-1);           // the last element
PrintLine(Items);
Items.Delete(1, 2);         // two elements, starting at index 1
PrintLine(Items);
Items.Clear();
PrintLine(Items.Size());
```

```text
[0, 0, 0, 0]
[3, 3, 3, 3]
[3, 7, 7, 3]
[3, 7, 9, 7, 3]
[3, 7, 9, 7, 3]
[3, 7, 3]
0
```

### Read an array

| Member | Result |
|---|---|
| `Size()`, `Count()` | The number of elements. |
| `&Get(Index, Default)` | The element, or `Default` when the index is out of range. |
| `Sorted()` | A sorted copy. The original is unchanged. |
| `Sum()` | The total of a numeric array. |
| `Take(N)`, `Skip(N)` | A copy of the first `N` elements, or without them. |
| `Concat(Other)` | A new array with the elements of both. |
| `Distinct()` | A copy without repeated values. |
| `Value in Items` | `true` when the array contains `Value`. |

`Get` is spelled with an `&` because `Get` is a reserved word. The same applies to `&Map` and `&ForEach`. More transformations (`Filter`, `Reduce`, `AnyMatch` and so on) are described in [Arrays and lazy sequences](../../standard-library/core-library/data-and-collections/sequences.md).

```topaz
var Items := [5, 3, 9];

PrintLine(Items.Size());
PrintLine(Items.&Get(1, -1));
PrintLine(Items.&Get(99, -1));
PrintLine(Items.Sum());
PrintLine(Items.Sorted());
PrintLine(Items.Take(2));
PrintLine(Items.Skip(1));
PrintLine(Items.Concat([1]));
PrintLine(9 in Items);
```

```text
3
3
-1
17
[3, 5, 9]
[5, 3]
[3, 9]
[5, 3, 9, 1]
true
```

## Out-of-range indexes

Reading or writing outside the array raises an error. Negative indexes count from the end, so `-1` is the last element and `-Size` is the first.

```topaz
var Items := [5, 3, 9];

PrintLine(Items[-1]);
PrintLine(Items[-3]);
try
  PrintLine(Items[3]);
except
  PrintLine('index out of range');
end;
try
  PrintLine(Items[-4]);
except
  PrintLine('index out of range');
end;
```

```text
9
5
index out of range
index out of range
```

Use `&Get` when a missing element is an expected case, and an index check when it is a bug.

## Arrays are shared

An array variable refers to its data. Assigning it to another variable, or passing it to a function, does not copy the elements:

```topaz
var Original := [5, 3, 9];
var Alias := Original;
Alias[0] := 100;
PrintLine(Original[0]);

var Copy := Original.Take(Original.Size());
Copy[0] := 1;
PrintLine(Original[0]);
```

```text
100
100
```

Transformations such as `Sorted`, `Take`, `Concat` and `Filter` return a new array, so use one of them when you need an independent copy.

## Iterate

```topaz
var Items := [5, 3, 9];

for var Item in Items do
  Print(Item, ' ');
PrintLine();

for var I in 0..Items.Size() - 1 do
  Print(I, '=', Items[I], ' ');
PrintLine();
```

```text
5 3 9 
0=5 1=3 2=9 
```

## Nested arrays

Name the inner type first, then use it as the element type:

```topaz
type Row = array of Integer;

var Grid: array of Row := [[1, 2], [3, 4]];
PrintLine(Grid[1][0]);
Grid[0][1] := 20;
PrintLine(Grid[0]);
```

```text
3
[1, 20]
```

## Common mistakes

- Using `Length(Items)`, `Items.Length()`, `Items.IndexOf()`, `Items.Contains()`, `Items.Reverse()` or `Items.Min()`. They do not exist. Use `Size()`, the `in` operator, or a [lazy sequence](../../standard-library/core-library/data-and-collections/sequences.md) with `TryMin` and `TryMax`.
- Writing `array of array of Integer`. Declare a named row type instead.
- Expecting `var Copy := Original` to copy.

## Syntax

```bnf
<Array Type> ::= "array" "of" <Type Name>
<Array Type Alias> ::= "type" <Identifier> "=" <Array Type> ";"
<Array Literal> ::= "[" [<Expression> ["," <Expression>]*] "]"
<Array Index> ::= <Expression> "[" <Expression> "]"
```
