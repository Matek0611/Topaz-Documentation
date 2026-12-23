---
description: Print text and read input in a console program.
tags:
    - Standard Library
    - Core Library
    - IO
---

# Standard Input/Output Utilities

These global functions require no import. `Print` and `PrintLine` display each argument in order without automatically adding spaces between arguments. Include separators explicitly or pass a formatted string.

## `Print`
Outputs one or more values to the standard output stream without appending a newline character.

```topaz
@VarArgs
function Print();
```

### Parameters

Values to display in order. Call `PrintLine()` without arguments to print a blank line.

### Returns

None.

## `PrintLine`

Outputs one or more values to the standard output stream, followed by a newline character.

```topaz
@VarArgs
function PrintLine();
```

### Parameters

One or more expressions or values of any type to display.

### Returns

None.

## `Scan`

Reads a single character from the standard input stream.

```topaz
function Scan(): WideChar;
```

### Parameters

None.

### Returns

The next captured input character as a WideChar.

## `ScanLine`

Reads an entire line of text from the standard input stream until a newline character is encountered.

```topaz
function ScanLine(): UnicodeString;
```

### Parameters

None.

### Returns

Returns the captured line as a `UnicodeString`.

## Prompt and read a line

Use `Print` for a prompt that should remain on the same line. Use `ScanLine` for a response that can contain spaces. Use `Scan` only when a single character is appropriate.

```topaz
Print('Display name: ');
var DisplayName := ScanLine();
if DisplayName = '' then
  PrintLine('No name entered.')
else
  PrintLine('Hello, ', DisplayName);
```

With `Jan Kowalski` as input, the response is `Hello, Jan Kowalski`. In an embedded interpreter, the host can supply input and receive output through [callbacks](../../../language-reference/extending-and-embedding.md#use-the-c-abi-from-a-host).

## How values are printed

`Print` and `PrintLine` convert every argument to text, so you rarely need `String(...)`. Arguments are joined with nothing between them.

| Value | Printed as |
|---|---|
| Integers | Digits, with a `-` sign when negative |
| `Double` | Shortest form up to 15 significant digits. `1.0` prints `1` and `0.1 + 0.2` prints `0.3`. Very large numbers use `E` notation. |
| `Single` | Its exact stored value, for example `1.100000024` for `1.1` |
| `Boolean` | `true` or `false` |
| `nil` | Nothing |
| `Char`, strings | The text itself, with no quotes |
| Arrays | `[1, 2, 3]`. Text items are shown in backticks: ``[`a`, `b`]``. |
| Maps | ``#[`key`: 1]`` |

```topaz
PrintLine(1, ' ', 1.0, ' ', 0.1 + 0.2, ' ', 1/3);
PrintLine(true, ' ', 'text');
PrintLine([1, 2, 3]);
PrintLine(['a', 'b']);
PrintLine([[1, 2], [3]]);
PrintLine(#['k': 1]);
PrintLine(1e20);
PrintLine(Single(1.1));
```

```text
1 1 0.3 0.333333333333333
true text
[1, 2, 3]
[`a`, `b`]
[[1, 2], [3]]
#[`k`: 1]
1E20
1.100000024
```

Numbers are not rounded for display beyond 15 digits. When you need a fixed number of decimals, round the value first or use a [`Decimal`](../math-and-computing/bytes-and-decimal.md).

## Build a line of output

Because there is no separator, mix text and values freely, and add the spaces yourself.

```topaz
var Name := 'Ann';
var Score := 92;
PrintLine(Name, ' scored ', Score, ' points');
Print('Loading');
for var I in 1..3 do
  Print('.');
PrintLine();
PrintLine('done');
```

```text
Ann scored 92 points
Loading...
done
```

## Special characters

Single-quoted strings have no escapes. Write control characters with `#` codes or use a double-quoted string, where backslash escapes work.

```topaz
PrintLine('one' + #9 + 'two');       // tab
PrintLine("first\nsecond");          // newline
PrintLine("say \"hi\"");
```

```text
one	two
first
second
say "hi"
```

## Reading input

- `ScanLine()` returns the next line **without** its line ending (both `\n` and `\r\n` are removed).
- `Scan()` returns one character and does not skip whitespace or a pending line ending.
- At the end of input both return an empty value (`''` for `ScanLine`), so a loop that reads until the user stops must test for it.

Given the two input lines `Ann Lee` and `xyz`:

```topaz
var Line := ScanLine();
PrintLine('[', Line, ']');
var First := Scan();
PrintLine(First, ' ', Integer(First));
PrintLine('[', ScanLine(), ']');
PrintLine('[', ScanLine(), ']');
```

```text
[Ann Lee]
x 120
[yz]
[]
```

The first `ScanLine` consumed the whole first line. `Scan` then took the `x` that begins the second line, and the next `ScanLine` returned the rest of that line. The last call found no more input and returned an empty string.

### Read until the input ends

```topaz
var Count := 0;
var Line := ScanLine();
while Line <> '' do begin
  Count := Count + 1;
  Line := ScanLine();
end;
PrintLine(Count, ' lines');
```

Run it with the input piped in:

```powershell
"a`nb`nc" | topaz count-lines.tpz
```

```text
3 lines
```

An empty line in the middle of the input also returns `''` and would end this loop early. If blank lines are meaningful, read the data with [streams](streams.md) instead.

## Output and errors

`Print` and `PrintLine` write to standard output, so shell redirection (`> out.txt`) and pipes capture them. For colors, cursor control and full-screen programs, see [Terminal](terminal.md).

## See also

- [Terminal](terminal.md)
- [Streams](streams.md)
- [Text functions](../text-and-encoding/text.md)
