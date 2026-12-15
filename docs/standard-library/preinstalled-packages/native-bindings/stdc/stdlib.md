---
tags:
    - Standard Library
    - Native Bindings
---

# StdC.StdLib

The C `stdlib.h` functions: allocation, number conversion, sorting, searching and environment access.

```topaz
use StdC.StdLib(...);
```

Requires a 64-bit target.

The signatures below are copied from the package source. See [StdC](index.md) for conventions that apply to every module.

## Example: Convert text and take an absolute value

```topaz
use StdC.StdLib(atoi, abs);

PrintLine(atoi('1234') + 1);
PrintLine(abs(-9));
```

```text
1235
9
```

## Functions

### `malloc`

```topaz
function malloc(size: LongNatural): Pointer;
```

### `calloc`

```topaz
function calloc(count: LongNatural, size: LongNatural): Pointer;
```

### `realloc`

```topaz
function realloc(blockValue: Pointer, size: LongNatural): Pointer;
```

### `free`

```topaz
function free(blockValue: Pointer);
```

### `atoi`

```topaz
function atoi(text: CString): Integer;
```

### `atol`

```topaz
function atol(text: CString): CLong;
```

### `atoll`

```topaz
function atoll(text: CString): LongInteger;
```

### `atof`

```topaz
function atof(text: CString): Double;
```

### `strtod`

```topaz
function strtod(text: CString, endPointer: Pointer): Double;
```

### `strtol`

```topaz
function strtol(text: CString, endPointer: Pointer, base: Integer): CLong;
```

### `strtoul`

```topaz
function strtoul(text: CString, endPointer: Pointer, base: Integer): CULong;
```

### `strtoll`

```topaz
function strtoll(text: CString, endPointer: Pointer, base: Integer): LongInteger;
```

### `strtoull`

```topaz
function strtoull(text: CString, endPointer: Pointer, base: Integer): LongNatural;
```

### `abs`

```topaz
function abs(value: Integer): Integer;
```

### `labs`

```topaz
function labs(value: CLong): CLong;
```

### `llabs`

```topaz
function llabs(value: LongInteger): LongInteger;
```

### `srand`

```topaz
function srand(seed: Natural);
```

### `rand`

```topaz
function rand(): Integer;
```

### `getenv`

```topaz
function getenv(name: CString): Pointer;
```

### `abort`

```topaz
function abort();
```

### `qsort`

```topaz
function qsort(base: Pointer, count: LongNatural, size: LongNatural, comparer: Pointer);
```

### `bsearch`

```topaz
function bsearch(key: Pointer, base: Pointer, count: LongNatural, size: LongNatural, comparer: Pointer): Pointer;
```

### `atexit`

```topaz
function atexit(handler: Pointer): Integer;
```
