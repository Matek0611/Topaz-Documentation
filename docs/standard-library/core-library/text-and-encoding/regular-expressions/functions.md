---
description: Test, search, replace and split text with a pattern.
tags:
    - Standard Library
    - Core Library
    - RegEx
---

# Functions

## `Match`

Tests whether the pattern matches anywhere in the input. Add `^` and `$` when validating the complete input rather than searching for a substring.

```topaz
function Match((APattern, AText): UnicodeString): Boolean;
```

### Parameters

1. `APattern` - the regular expression pattern to match.
2. `AText` - the target input string to evaluate.

### Returns

Returns `true` if the pattern matches. Returns `false` if no match is found or if the pattern cannot compile.

## `Search`

Searches the input for nonempty matches and captures their details.

```topaz
function Search((APattern, AText): UnicodeString): RegExMatches;
```

### Parameters

1. `APattern` - the regular expression pattern to search for.
2. `AText` - the target input string to scan.

### Returns

A [`RegExMatches`][RegExMatches] array containing a capture map for each reported occurrence. If the pattern cannot compile or produces no results, the array is empty. Matches never overlap: each search resumes right after the previous match, so `aa` finds two matches in `aaaa`. Zero-width matches are not reported.

## `Replace`

Replaces occurrences of a regular expression pattern within the input string with a specified replacement string.

```topaz
function Replace(
    (APattern, AText, AReplacement): UnicodeString,
    ACount: LongInteger := 0
): UnicodeString;
```

### Parameters

1. `APattern` - the regular expression pattern to match.
2. `AText` - the input string in which to perform the replacement.
3. `AReplacement` - the replacement string to substitute for each match.
4. *Optional* `ACount` - leave this at `0` to replace throughout the input. A value of `1` replaces only the first match. The current implementation also stops after the first replacement for larger positive values, so do not use them to request an exact replacement count.

### Returns

A new `UnicodeString` with the replacements applied. A pattern that cannot compile returns an empty string. Use `$&` or `$0` in a replacement to insert the whole match, `$1` and higher numbers for indexed captures, `${name}` for a named capture, and `$$` for a literal dollar sign. Use an ordinary string for `${name}` so Topaz does not interpret it as string interpolation.

## Examples

The following example demonstrates how to validate, extract, and reformat dates using the functions mentioned above:

### 1. Detect text shaped like an ISO date

Code:

```topaz linenums="1"
PrintLine(
  Core.RegEx.Match(
    '\d{4}-\d{2}-\d{2}', 
    'Event date: 2026-08-02'
  )
);
```
Output:

```
true
```

The pattern checks the shape only. It does not verify that the month and day form a valid calendar date.

### 2. Extract matches and named groups (year, month, day)

Code:

```topaz linenums="1"
var Dates := Core.RegEx.Search(
  '(?<year>\d{4})-(?<month>\d{2})-(?<day>\d{2})',
  'Today is 2026-08-02, next week is 2026-08-09.'
);
for var DateMatch in Dates do
  PrintLine(DateMatch['day'], '/', DateMatch['month'], '/', DateMatch['year']);
```

Output:

```
02/08/2026
09/08/2026
```

The pattern requires all three captures. For optional captures, check whether the key exists before reading it. See [Auxiliary Types](types.md) for the keys used by `Search`.

### 3. Reformat ISO dates (YYYY-MM-DD) to European format (DD/MM/YYYY)

Code:

```topaz linenums="1"
PrintLine(
  Core.RegEx.Replace(
    '(\d{4})-(\d{2})-(\d{2})',
    'today is 2026-07-10', 
    '$3/$2/$1'
  )
);
```

Output:

```
today is 10/07/2026
```

### 4. Replace every occurrence of a single character

Adjacent matches are all replaced, and the text between matches is kept.

```topaz
PrintLine(Core.RegEx.Replace('a', 'banana', 'X'));
PrintLine(Core.RegEx.Replace('l', 'Hello', 'L'));
PrintLine(Core.RegEx.Replace('\s+', 'a  b   c', ' '));
```

```text
bXnXnX
HeLLo
a b c
```

### 5. Count the matches

```topaz
PrintLine(Core.RegEx.Search('l', 'Hello').Size());
PrintLine(Core.RegEx.Search('\d', 'a1b22c').Size());
PrintLine(Core.RegEx.Search('aa', 'aaaa').Size());
```

```text
2
3
2
```

[RegExMatches]: types.md