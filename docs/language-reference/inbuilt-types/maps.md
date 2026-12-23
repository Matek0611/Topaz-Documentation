---
description: Create maps that associate keys with values, and read and change their entries.
icon: material/book-settings-outline
tags:
    - Build-in Type
    - Language Reference
---

# Maps

Maps associate keys with values. Map literals use `#[Key: Value]`:

```topaz
var Options := #['City': 'Siedlce', 'Count': 3];
var Count := Options['Count'];
```

A map type is declared as `map of (KeyType, ValueType)`:

```topaz
var Scores: map of (String, Integer);
Scores['Jan Kowalski'] := 100;
```

Map values may be read and assigned with square-bracket indexing. Use `Key in Map` to test for a key before looking it up: indexing a missing key raises an error, and `??` does not catch it. String keys are case-sensitive. A map literal constructs a `map of (Auto, Auto)`. For a map with explicit key and value types, declare it first and add entries by key.

`@MapArgs` is a separate calling convention. It makes a `MapArgs` map available inside the function and normalizes argument names to uppercase. See [Functions](../composition-oriented-programming/functions.md).

## Read an optional setting

Set a default before reading any overrides. Test membership before indexing so the missing-key case follows ordinary control flow rather than raising an error.

```topaz
var Settings: map of (String, Integer);
Settings['retries'] := 3;
var RetryLimit := 1;
var Timeout := 30;

if 'retries' in Settings then
  RetryLimit := Settings['retries'];
if 'timeout' in Settings then
  Timeout := Settings['timeout'];

PrintLine(RetryLimit);
PrintLine(Timeout);
```

The retry limit becomes `3`, and the timeout remains `30`. The lookup for `'timeout'` never runs. A map distinguishes the absence of a key from a present key whose value happens to be `0`.

## Add, replace and test keys

Assigning to a key adds it when it is new and replaces the value when it exists. The `in` operator tests for a key without raising.

```topaz
var Ages := #['Ann': 31, 'Bob': 27];

Ages['Cy'] := 40;     // new key
Ages['Ann'] := 32;    // replaces 31

PrintLine(Ages['Ann']);
PrintLine('Cy' in Ages);
PrintLine('Zed' in Ages);
PrintLine(not ('Zed' in Ages));
```

```text
32
true
false
true
```

## Read a missing key

Indexing a key that is not in the map raises an error. The `??` operator does **not** turn that into a default. Test with `in` first:

```topaz
var Ages := #['Ann': 31];

try
  PrintLine(Ages['Zed']);
except
  PrintLine('missing key raises');
end;

var Age := 0;
if 'Zed' in Ages then
  Age := Ages['Zed'];
PrintLine(Age);
```

```text
missing key raises
0
```

## Iterate

A `for ... in` loop over a map visits its keys. Read each value by indexing.

```topaz
var Ages := #['Ann': 31];
Ages['Bob'] := 27;

var Total := 0;
for var Name in Ages do
  Total := Total + Ages[Name];
PrintLine(Total);
```

```text
58
```

!!! warning
    The order of the keys is not specified. Do not rely on it. When you need an order, collect the keys into an array and sort them, or keep a separate ordered list.

## Typed and untyped maps

| Declaration | Meaning |
|---|---|
| `#['a': 1]` | A `map of (Auto, Auto)`. Any key and value types. |
| `map of (String, Integer)` | Keys are strings and values are integers. |
| `map of (String, auto)` | String keys with values of mixed types. |
| `map of (auto, Integer)` | Keys of mixed types with integer values. |

```topaz
var Mixed: map of (String, auto) := #['n': 1, 's': 'two'];
PrintLine(Mixed['n']);
PrintLine(Mixed['s']);

var Names: map of (Integer, String) := #[1: 'one', 2: 'two'];
PrintLine(Names[2]);
```

```text
1
two
two
```

An empty literal `#[]` is accepted wherever a typed map is expected.

## Sharing and copying

A map is a reference. Two variables of the **same map type** refer to the same data, and a function that receives a map can change the caller's map:

```topaz
var Scores: map of (String, Integer) := #['Ann': 1];

function Bump(Table: map of (String, Integer));
  Table['Ann'] := Table['Ann'] + 1;
end;

var Alias: map of (String, Integer) := Scores;
Alias['Ann'] := 10;
PrintLine(Scores['Ann']);

Bump(Scores);
PrintLine(Scores['Ann']);
```

```text
10
11
```

Assigning an untyped map (such as a literal held in a variable) to a differently typed variable **converts** it, so the new variable is independent of the original:

```topaz
var Source := #['Ann': 31];
var Typed: map of (String, Integer) := Source;
Typed['Ann'] := 99;
PrintLine(Source['Ann']);
```

```text
31
```

## Common mistakes

- Using `Map.Size()`, `Keys()` or `Remove()`. Maps have no members. Use indexing, `in` and `for ... in`.
- Expecting `Map[Key] ?? Default` to work. Test with `in` instead.
- Depending on key order.
- Expecting a typed copy to follow later changes to the original.

## Syntax

```bnf
<Map Type> ::= "map" "of" "(" <Type Name> "," <Type Name> ")"
<Map Literal> ::= "#[" [<Map Entry> {"," <Map Entry>} [","]] "]"
<Map Entry> ::= <Expression> ":" <Expression>
<Map Index> ::= <Expression> "[" <Expression> "]"
```