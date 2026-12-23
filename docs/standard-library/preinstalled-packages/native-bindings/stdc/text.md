---
description: Topaz helpers that convert between Topaz strings and null-terminated C text.
tags:
    - Standard Library
    - Preinstalled Packages
    - Native Bindings
---

# StdC.Text

Topaz helpers that convert between Topaz strings and null-terminated C text.

```topaz
use StdC.Text(*);
```

## Example: Round-trip UTF-8 text through C memory

```topaz
use StdC.Text(ToPointer, FromPointer);
use StdC.StdLib(free);

var Native := ToPointer('zażółć');
PrintLine(FromPointer(Native));
free(Native);
```

```text
zażółć
```

## Functions

### `FromBytes`

Decodes up to `ABytes` bytes of UTF-8 data and stops at the first zero byte. Malformed sequences become U+FFFD.

```topaz
function FromBytes(Source: Pointer, ABytes: Integer): String;
```

### `FromPointer`

Copies a null-terminated UTF-8 C string into a Topaz string. `nil` gives an empty string.

```topaz
function FromPointer(Source: Pointer): String;
```

### `FromSystemPointer`

Copies a null-terminated string in the system ANSI code page, as returned by narrow Windows CRT calls. `nil` gives an empty string.

```topaz
function FromSystemPointer(Source: Pointer): String;
```

### `ToPointer`

Allocates a null-terminated UTF-8 copy of a string. Release it with `free`.

```topaz
function ToPointer(Text: String): Pointer;
```
