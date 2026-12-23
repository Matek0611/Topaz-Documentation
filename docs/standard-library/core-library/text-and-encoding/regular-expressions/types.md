---
description: The types that hold the results of a search.
tags:
    - Standard Library
    - Core Library
    - RegEx
---

# Auxiliary Types

## `RegExMatch`

`RegExMatch` is the string-to-string map for one occurrence. The whole match uses its one-based occurrence number as a string key, such as `'1'`. A named capture uses the name from the pattern. An unnamed capture uses `occurrence.group`, such as `'1.2'`. Captures that are empty or did not participate are omitted. Test for a key before indexing when the capture is optional.

```topaz
type
  RegExMatch = map of (UnicodeString, UnicodeString);
```

## `RegExMatches`

`RegExMatches` is the zero-indexed array returned by `Core.RegEx.Search`. For the first result, index the array at `0` and use the map key `'1'` for the entire match. This difference matters because array indexes are integers and capture keys are strings.

```topaz
type
  RegExMatches = array of RegExMatch;
```

## Reading the keys

Each occurrence is its own `RegExMatch`. Which keys it contains depends on the pattern and on the occurrence number, which counts from `1` for the first occurrence.

| Key | Holds |
|---|---|
| `'N'` (the occurrence number) | The whole match of occurrence `N`. |
| `'name'` | A named capture such as `(?<year>...)`. |
| `'N.G'` | Capture group `G` of occurrence `N`, for a group without a name. |

```topaz
var Found := Core.RegEx.Search('(?<year>\d{4})-(\d{2})', 'a 2026-08 b 2027-09');

PrintLine(Found.Size());
PrintLine(Found[0]['1']);
PrintLine(Found[0]['year']);
PrintLine(Found[0]['1.2']);
PrintLine(Found[1]['2']);
PrintLine(Found[1]['year']);
PrintLine(Found[1]['2.2']);
```

```text
2
2026-08
2026
08
2027-09
2027
09
```

Note that the whole-match key of the **second** occurrence is `'2'`, not `'1'`. Only the array index restarts at zero.

## Test before reading

Indexing a key that is not in the map raises an error, so use `in` for any capture that can be absent:

```topaz
var Found := Core.RegEx.Search('x(y)?', 'x');

PrintLine('1' in Found[0]);
PrintLine('1.1' in Found[0]);
```

```text
true
false
```

The group `(y)?` did not take part in the match, so its key is missing.

## No match

`Search` returns an empty array when nothing matches, so check its size:

```topaz
var Found := Core.RegEx.Search('zzz', 'abc');
PrintLine(Found.Size());
```

```text
0
```

Neither type has members of its own. `RegExMatch` is a map, so it supports indexing, `in` and `for ... in` over its keys, but not `Size()`. See [Maps](../../../../language-reference/inbuilt-types/maps.md).
