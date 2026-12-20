---
tags:
    - Standard Library
    - Native Bindings
---

# StdC.Time

The C `time.h` functions.

```topaz
use StdC.Time(...);
```

Requires a 64-bit target.

The signatures below are copied from the package source. See [StdC](index.md) for conventions that apply to every module.

## Functions

### `time`

```topaz
function time(timer: Pointer): time_t;
```

### `time`

```topaz
function time(ref timer: LongInteger): time_t;
```

### `clock`

```topaz
function clock(): clock_t;
```

### `difftime`

```topaz
function difftime(finish: LongInteger, start: LongInteger): Double;
```

### `ctime`

```topaz
function ctime(ref timer: LongInteger): Pointer;
```

### `gmtime`

```topaz
function gmtime(ref timer: LongInteger): Pointer;
```

### `localtime`

```topaz
function localtime(ref timer: LongInteger): Pointer;
```

### `mktime`

```topaz
function mktime(ref parts: tm): time_t;
```

### `asctime`

```topaz
function asctime(ref parts: tm): Pointer;
```

### `strftime`

```topaz
function strftime(buffer: Pointer, size: size_t, format: CString, ref parts: tm): size_t;
```
