---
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
| `SplitLines(Text)`, `JoinLines(Items, Separator)` | Split text at line boundaries or join an array of strings with an explicit separator. |
| `CharCode(Text, Index)`, `FromCharCode(Code)` | Read a code unit at an offset or construct text from a character code. |

```topaz
use Core.Text(Trim, Find, Copy);

var Entry := Trim('  status=ready  ');
var Separator := Find(Entry, '=', 0);
if Separator >= 0 then
  PrintLine(Copy(Entry, Separator + 1, 5));
```

This prints `ready`. Test the search result before adding one to the offset. A UTF-16 offset is not an on-screen column or a count of grapheme clusters.
