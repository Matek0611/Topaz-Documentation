---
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