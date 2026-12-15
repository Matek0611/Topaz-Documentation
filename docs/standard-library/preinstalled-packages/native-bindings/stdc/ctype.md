---
tags:
    - Standard Library
    - Native Bindings
---

# StdC.Ctype

The C `ctype.h` character classification and case conversion functions. They work on character codes.

```topaz
use StdC.Ctype(...);
```

Requires a 64-bit target.

The signatures below are copied from the package source. See [StdC](index.md) for conventions that apply to every module.

## Example: Classify and convert characters

```topaz
use StdC.Ctype(toupper, isdigit);

PrintLine(toupper(97));              // the code of 'A'
PrintLine(isdigit(53) <> 0);         // '5'
PrintLine(isdigit(65) <> 0);         // 'A'
```

```text
65
true
false
```

## Functions

### `isalnum`

```topaz
function isalnum(character: Integer): Integer;
```

### `isalpha`

```topaz
function isalpha(character: Integer): Integer;
```

### `isblank`

```topaz
function isblank(character: Integer): Integer;
```

### `iscntrl`

```topaz
function iscntrl(character: Integer): Integer;
```

### `isdigit`

```topaz
function isdigit(character: Integer): Integer;
```

### `isgraph`

```topaz
function isgraph(character: Integer): Integer;
```

### `islower`

```topaz
function islower(character: Integer): Integer;
```

### `isprint`

```topaz
function isprint(character: Integer): Integer;
```

### `ispunct`

```topaz
function ispunct(character: Integer): Integer;
```

### `isspace`

```topaz
function isspace(character: Integer): Integer;
```

### `isupper`

```topaz
function isupper(character: Integer): Integer;
```

### `isxdigit`

```topaz
function isxdigit(character: Integer): Integer;
```

### `tolower`

```topaz
function tolower(character: Integer): Integer;
```

### `toupper`

```topaz
function toupper(character: Integer): Integer;
```
