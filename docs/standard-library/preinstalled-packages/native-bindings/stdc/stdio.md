---
tags:
    - Standard Library
    - Native Bindings
---

# StdC.Stdio

The C `stdio.h` functions, including the variadic `printf` family.

```topaz
use StdC.Stdio(...);
```

Requires a 64-bit target.

The signatures below are copied from the package source. See [StdC](index.md) for conventions that apply to every module.

## Constants

```topaz
const SEEK_SET := 0;
const SEEK_CUR := 1;
const SEEK_END := 2;
```

## Functions

### `fopen`

```topaz
function fopen(path: CString, mode: CString): FILE;
```

### `freopen`

```topaz
function freopen(path: CString, mode: CString, stream: FILE): FILE;
```

### `fclose`

```topaz
function fclose(stream: FILE): Integer;
```

### `fflush`

```topaz
function fflush(stream: FILE): Integer;
```

### `fread`

```topaz
function fread(buffer: Pointer, size: LongNatural, count: LongNatural, stream: FILE): LongNatural;
```

### `fwrite`

```topaz
function fwrite(buffer: Pointer, size: LongNatural, count: LongNatural, stream: FILE): LongNatural;
```

### `fwrite`

```topaz
function fwrite(buffer: CString, size: LongNatural, count: LongNatural, stream: FILE): LongNatural;
```

### `fseek`

```topaz
function fseek(stream: FILE, offset: CLong, origin: Integer): Integer;
```

### `ftell`

```topaz
function ftell(stream: FILE): CLong;
```

### `rewind`

```topaz
function rewind(stream: FILE);
```

### `feof`

```topaz
function feof(stream: FILE): Integer;
```

### `ferror`

```topaz
function ferror(stream: FILE): Integer;
```

### `clearerr`

```topaz
function clearerr(stream: FILE);
```

### `fgetc`

```topaz
function fgetc(stream: FILE): Integer;
```

### `fputc`

```topaz
function fputc(character: Integer, stream: FILE): Integer;
```

### `fgets`

```topaz
function fgets(buffer: Pointer, size: Integer, stream: FILE): Pointer;
```

### `fputs`

```topaz
function fputs(text: CString, stream: FILE): Integer;
```

### `ungetc`

```topaz
function ungetc(character: Integer, stream: FILE): Integer;
```

### `getchar`

```topaz
function getchar(): Integer;
```

### `putchar`

```topaz
function putchar(character: Integer): Integer;
```

### `puts`

```topaz
function puts(text: CString): Integer;
```

### `setbuf`

```topaz
function setbuf(stream: FILE, buffer: Pointer);
```

### `setvbuf`

```topaz
function setvbuf(stream: FILE, buffer: Pointer, mode: Integer, size: LongNatural): Integer;
```

### `tmpfile`

```topaz
function tmpfile(): FILE;
```

### `remove`

```topaz
function remove(path: CString): Integer;
```

### `rename`

```topaz
function rename(oldPath: CString, newPath: CString): Integer;
```

### `perror`

```topaz
function perror(prefix: CString);
```

### `printf`

```topaz
function printf(format: CString): Integer;
```

### `fprintf`

```topaz
function fprintf(stream: FILE, format: CString): Integer;
```

### `sprintf`

```topaz
function sprintf(buffer: Pointer, format: CString): Integer;
```
