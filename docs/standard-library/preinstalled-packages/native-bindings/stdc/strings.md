---
tags:
    - Standard Library
    - Native Bindings
---

# StdC.Strings

The C `string.h` functions for memory blocks and null-terminated strings, plus `Blank` for creating output buffers.

```topaz
use StdC.Strings(...);
```

Requires a 64-bit target.

The signatures below are copied from the package source. See [StdC](index.md) for conventions that apply to every module.

## Example: Measure and compare C strings

```topaz
use StdC.Strings(strlen, strcmp);

PrintLine(strlen('hello'));
PrintLine(strcmp('a', 'b') < 0);
```

```text
5
true
```

## Functions

### `memcpy`

```topaz
function memcpy(target: Pointer, source: Pointer, size: LongNatural): Pointer;
```

### `memcpy`

```topaz
function memcpy(target: CString, source: Pointer, size: LongNatural): Pointer;
```

### `memcpy`

```topaz
function memcpy(target: Pointer, source: CString, size: LongNatural): Pointer;
```

### `memcpy`

```topaz
function memcpy(ref target: TinyInteger, source: Pointer, size: LongNatural): Pointer;
```

### `memcpy`

```topaz
function memcpy(ref target: TinyNatural, source: Pointer, size: LongNatural): Pointer;
```

### `memcpy`

```topaz
function memcpy(ref target: SmallInteger, source: Pointer, size: LongNatural): Pointer;
```

### `memcpy`

```topaz
function memcpy(ref target: SmallNatural, source: Pointer, size: LongNatural): Pointer;
```

### `memcpy`

```topaz
function memcpy(ref target: Integer, source: Pointer, size: LongNatural): Pointer;
```

### `memcpy`

```topaz
function memcpy(ref target: Natural, source: Pointer, size: LongNatural): Pointer;
```

### `memcpy`

```topaz
function memcpy(ref target: LongInteger, source: Pointer, size: LongNatural): Pointer;
```

### `memcpy`

```topaz
function memcpy(ref target: LongNatural, source: Pointer, size: LongNatural): Pointer;
```

### `memcpy`

```topaz
function memcpy(ref target: Single, source: Pointer, size: LongNatural): Pointer;
```

### `memcpy`

```topaz
function memcpy(ref target: Double, source: Pointer, size: LongNatural): Pointer;
```

### `memcpy`

```topaz
function memcpy(target: Pointer, ref source: TinyInteger, size: LongNatural): Pointer;
```

### `memcpy`

```topaz
function memcpy(target: Pointer, ref source: TinyNatural, size: LongNatural): Pointer;
```

### `memcpy`

```topaz
function memcpy(target: Pointer, ref source: SmallInteger, size: LongNatural): Pointer;
```

### `memcpy`

```topaz
function memcpy(target: Pointer, ref source: SmallNatural, size: LongNatural): Pointer;
```

### `memcpy`

```topaz
function memcpy(target: Pointer, ref source: Integer, size: LongNatural): Pointer;
```

### `memcpy`

```topaz
function memcpy(target: Pointer, ref source: Natural, size: LongNatural): Pointer;
```

### `memcpy`

```topaz
function memcpy(target: Pointer, ref source: LongInteger, size: LongNatural): Pointer;
```

### `memcpy`

```topaz
function memcpy(target: Pointer, ref source: LongNatural, size: LongNatural): Pointer;
```

### `memcpy`

```topaz
function memcpy(target: Pointer, ref source: Single, size: LongNatural): Pointer;
```

### `memcpy`

```topaz
function memcpy(target: Pointer, ref source: Double, size: LongNatural): Pointer;
```

### `memmove`

```topaz
function memmove(target: Pointer, source: Pointer, size: LongNatural): Pointer;
```

### `memset`

```topaz
function memset(target: Pointer, value: Integer, size: LongNatural): Pointer;
```

### `memcmp`

```topaz
function memcmp(left: Pointer, right: Pointer, size: LongNatural): Integer;
```

### `memchr`

```topaz
function memchr(blockValue: Pointer, value: Integer, size: LongNatural): Pointer;
```

### `strlen`

```topaz
function strlen(text: Pointer): LongNatural;
```

### `strlen`

```topaz
function strlen(text: CString): LongNatural;
```

### `strcmp`

```topaz
function strcmp(left: CString, right: CString): Integer;
```

### `strcmp`

```topaz
function strcmp(left: Pointer, right: Pointer): Integer;
```

### `strncmp`

```topaz
function strncmp(left: CString, right: CString, count: LongNatural): Integer;
```

### `strcoll`

```topaz
function strcoll(left: CString, right: CString): Integer;
```

### `strcpy`

```topaz
function strcpy(target: Pointer, source: CString): Pointer;
```

### `strcpy`

```topaz
function strcpy(target: CString, source: CString): Pointer;
```

### `strncpy`

```topaz
function strncpy(target: Pointer, source: CString, count: LongNatural): Pointer;
```

### `strcat`

```topaz
function strcat(target: Pointer, source: CString): Pointer;
```

### `strncat`

```topaz
function strncat(target: Pointer, source: CString, count: LongNatural): Pointer;
```

### `strchr`

```topaz
function strchr(text: Pointer, character: Integer): Pointer;
```

### `strrchr`

```topaz
function strrchr(text: Pointer, character: Integer): Pointer;
```

### `strstr`

```topaz
function strstr(text: Pointer, part: CString): Pointer;
```

### `strpbrk`

```topaz
function strpbrk(text: Pointer, characters: CString): Pointer;
```

### `strspn`

```topaz
function strspn(text: CString, accept: CString): LongNatural;
```

### `strcspn`

```topaz
function strcspn(text: CString, reject: CString): LongNatural;
```

### `strtok`

```topaz
function strtok(text: Pointer, delimiters: CString): Pointer;
```

### `strerror`

```topaz
function strerror(errorNumber: Integer): Pointer;
```

### `strxfrm`

```topaz
function strxfrm(target: Pointer, source: CString, count: LongNatural): LongNatural;
```

### `Blank`

Returns a string of `ACount` spaces, used to size output buffers.

```topaz
function Blank(ACount: Integer): String;
```
