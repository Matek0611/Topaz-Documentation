---
description: Normalize, search, split and join text.
tags:
    - Standard Library
    - Core Library
---

# Text Operations

`Core.Text` works with Topaz strings. Use it to normalize input, find literal substrings, or split text into lines. Use [regular expressions](regular-expressions/index.md) when you need a pattern rather than a literal substring.

| Function | Behavior |
|---|---|
| `Length(Text)` | Returns the length in UTF-16 code units. |
| `Copy(Text, Start, Count)` | Returns a substring starting at a zero-based offset. |
| `Insert(Text, Index, Part)` | Returns new text with `Part` inserted at the offset. |
| `Delete(Text, Index, Count)` | Returns new text with the specified span removed. |
| `Find(Text, Part, Start)` | Returns a zero-based match offset, or `-1` if no match is found. |
| `Upper(Text)`, `Lower(Text)`, `Trim(Text)` | Return normalized text without modifying the original string. |
| `SplitLines(Text)`, `JoinLines(Items, Separator)` | Split normalized text at line feeds or join an array of strings with an explicit separator. |
| `CharCode(Text, Index)`, `FromCharCode(Code)` | Read a UTF-16 code unit or construct a one-unit string. `CharCode` returns `-1` outside the string. `FromCharCode` uses the low 16 bits of the argument. |

## Work with source lines

| Function | Contract |
|---|---|
| `Indent(Line): LongInteger` | Counts leading ASCII spaces. Returns `-1` for an empty or all-space line. A tab is not counted as a space. |
| `JoinRange(Items, From, Count, MaxChars): String` | Joins up to `Count` items from a zero-based offset. Appends a line feed after each selected item, even the last. A positive `MaxChars` caps the length of each item in UTF-16 code units. |
| `WordBlob(Items, From, To): String` | Collects unique word candidates from an inclusive range of source lines. Intended for editor suggestions, not general tokenization or language-aware word breaking. |
| `ScanCode(Line, State, Spec): String` | Scans a line for an editor syntax highlighter. The first return code unit is the next scanner state and the remaining units form triples of start offset, end offset, and span kind. The result is a packed string, not display text. |

## Extract a value after a delimiter

```topaz
use Core.Text(Trim, Find, Copy);

var Entry := Trim('  status=ready  ');
var Separator := Find(Entry, '=', 0);
if Separator >= 0 then
  PrintLine(Copy(Entry, Separator + 1, 5));
```

This prints `ready`. Test the search result before adding one to the offset. A UTF-16 offset is not an on-screen column or a count of grapheme clusters.

## Understand offsets and normalization

`Copy` clamps negative starts and counts to zero. `Insert` clamps its index to the bounds of the text. `Find` performs a case-sensitive search and clamps a negative start to zero. Use the same offset units for search and slicing.

`SplitLines` discards carriage returns and expands each tab to two spaces before splitting on line feeds. Do not use it to preserve the original layout of text with tabs or to parse CSV. For reading lines from a UTF-8 stream, see [Streams](../files-streams-and-console/streams.md).

```topaz
use Core.Text(SplitLines, CharCode);

var Lines := SplitLines('A' + #9 + 'B' + #13 + #10 + 'C');
PrintLine('[', Lines[0], ']');
PrintLine('[', Lines[1], ']');
PrintLine(CharCode('A', 1));
```

The output is `[A  B]`, `[C]`, and `-1`. The two spaces between `A` and `B` replace the tab.
