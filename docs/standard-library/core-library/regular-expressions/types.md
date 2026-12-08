---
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
