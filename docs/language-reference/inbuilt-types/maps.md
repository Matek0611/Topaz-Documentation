---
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

## Syntax

```bnf
<Map Type> ::= "map" "of" "(" <Type Name> "," <Type Name> ")"
<Map Literal> ::= "#[" [<Map Entry> {"," <Map Entry>} [","]] "]"
<Map Entry> ::= <Expression> ":" <Expression>
<Map Index> ::= <Expression> "[" <Expression> "]"
```