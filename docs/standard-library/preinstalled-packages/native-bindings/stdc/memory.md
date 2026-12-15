---
tags:
    - Standard Library
    - Native Bindings
---

# StdC.Memory

Topaz helpers for raw memory: allocation, pointer arithmetic and typed reads and writes. Access is unchecked.

```topaz
use StdC.Memory(...);
```

Requires a 64-bit target.

The signatures below are copied from the package source. See [StdC](index.md) for conventions that apply to every module.

## Example: Allocate a block and use it as two integers

```topaz
use StdC.Memory(Alloc, WriteInt32, ReadInt32);
use StdC.StdLib(free);

var Block := Alloc(16);          // zero-initialized
WriteInt32(Block, 42, 0);
WriteInt32(Block, 7, 4);
PrintLine(ReadInt32(Block, 0));
PrintLine(ReadInt32(Block, 4));
PrintLine(ReadInt32(Block, 8));  // never written, still zero
free(Block);                     // blocks from Alloc are released with free
```

```text
42
7
0
```

## Functions

### `AddressOf`

Returns the numeric address of a pointer, or 0 for `nil`.

```topaz
function AddressOf(Block: Pointer): LongNatural;
```

### `FromAddress`

Returns a pointer for a numeric address.

```topaz
function FromAddress(Value: LongNatural): Pointer;
```

### `Offset`

Returns the pointer `ABytes` bytes past `Block`. A negative value moves backwards.

```topaz
function Offset(Block: Pointer, ABytes: LongInteger): Pointer;
```

### `Alloc`

Allocates a zero-initialized block of `Size` bytes. Release it with `free`. Raises an error when allocation fails.

```topaz
function Alloc(Size: Integer): Pointer;
```

### `Resize`

Resizes a block. The old pointer is invalid afterwards, and the added bytes are not initialized.

```topaz
function Resize(Block: Pointer, Size: Integer): Pointer;
```

### `ReadInt8`

Reads a 8-bit signed integer from the address `AOffset` bytes past `Block`. The access is not bounds checked.

```topaz
function ReadInt8(Block: Pointer, AOffset: Integer := 0): TinyInteger;
```

### `WriteInt8`

Writes a 8-bit signed integer to the address `AOffset` bytes past `Block`. The access is not bounds checked.

```topaz
function WriteInt8(Block: Pointer, Value: TinyInteger, AOffset: Integer := 0);
```

### `ReadUInt8`

Reads a 8-bit unsigned integer from the address `AOffset` bytes past `Block`. The access is not bounds checked.

```topaz
function ReadUInt8(Block: Pointer, AOffset: Integer := 0): TinyNatural;
```

### `WriteUInt8`

Writes a 8-bit unsigned integer to the address `AOffset` bytes past `Block`. The access is not bounds checked.

```topaz
function WriteUInt8(Block: Pointer, Value: TinyNatural, AOffset: Integer := 0);
```

### `ReadInt16`

Reads a 16-bit signed integer from the address `AOffset` bytes past `Block`. The access is not bounds checked.

```topaz
function ReadInt16(Block: Pointer, AOffset: Integer := 0): SmallInteger;
```

### `WriteInt16`

Writes a 16-bit signed integer to the address `AOffset` bytes past `Block`. The access is not bounds checked.

```topaz
function WriteInt16(Block: Pointer, Value: SmallInteger, AOffset: Integer := 0);
```

### `ReadUInt16`

Reads a 16-bit unsigned integer from the address `AOffset` bytes past `Block`. The access is not bounds checked.

```topaz
function ReadUInt16(Block: Pointer, AOffset: Integer := 0): SmallNatural;
```

### `WriteUInt16`

Writes a 16-bit unsigned integer to the address `AOffset` bytes past `Block`. The access is not bounds checked.

```topaz
function WriteUInt16(Block: Pointer, Value: SmallNatural, AOffset: Integer := 0);
```

### `ReadInt32`

Reads a 32-bit signed integer from the address `AOffset` bytes past `Block`. The access is not bounds checked.

```topaz
function ReadInt32(Block: Pointer, AOffset: Integer := 0): Integer;
```

### `WriteInt32`

Writes a 32-bit signed integer to the address `AOffset` bytes past `Block`. The access is not bounds checked.

```topaz
function WriteInt32(Block: Pointer, Value: Integer, AOffset: Integer := 0);
```

### `ReadUInt32`

Reads a 32-bit unsigned integer from the address `AOffset` bytes past `Block`. The access is not bounds checked.

```topaz
function ReadUInt32(Block: Pointer, AOffset: Integer := 0): Natural;
```

### `WriteUInt32`

Writes a 32-bit unsigned integer to the address `AOffset` bytes past `Block`. The access is not bounds checked.

```topaz
function WriteUInt32(Block: Pointer, Value: Natural, AOffset: Integer := 0);
```

### `ReadInt64`

Reads a 64-bit signed integer from the address `AOffset` bytes past `Block`. The access is not bounds checked.

```topaz
function ReadInt64(Block: Pointer, AOffset: Integer := 0): LongInteger;
```

### `WriteInt64`

Writes a 64-bit signed integer to the address `AOffset` bytes past `Block`. The access is not bounds checked.

```topaz
function WriteInt64(Block: Pointer, Value: LongInteger, AOffset: Integer := 0);
```

### `ReadUInt64`

Reads a 64-bit unsigned integer from the address `AOffset` bytes past `Block`. The access is not bounds checked.

```topaz
function ReadUInt64(Block: Pointer, AOffset: Integer := 0): LongNatural;
```

### `WriteUInt64`

Writes a 64-bit unsigned integer to the address `AOffset` bytes past `Block`. The access is not bounds checked.

```topaz
function WriteUInt64(Block: Pointer, Value: LongNatural, AOffset: Integer := 0);
```

### `ReadSingle`

Reads a 32-bit floating point number from the address `AOffset` bytes past `Block`. The access is not bounds checked.

```topaz
function ReadSingle(Block: Pointer, AOffset: Integer := 0): Single;
```

### `WriteSingle`

Writes a 32-bit floating point number to the address `AOffset` bytes past `Block`. The access is not bounds checked.

```topaz
function WriteSingle(Block: Pointer, Value: Single, AOffset: Integer := 0);
```

### `ReadDouble`

Reads a 64-bit floating point number from the address `AOffset` bytes past `Block`. The access is not bounds checked.

```topaz
function ReadDouble(Block: Pointer, AOffset: Integer := 0): Double;
```

### `WriteDouble`

Writes a 64-bit floating point number to the address `AOffset` bytes past `Block`. The access is not bounds checked.

```topaz
function WriteDouble(Block: Pointer, Value: Double, AOffset: Integer := 0);
```
