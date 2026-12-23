---
description: Core.Streams provides byte streams, UTF-8 text readers and writers, and lazy sequence operations.
tags:
    - Standard Library
    - Core Library
    - System
---

# Streams

`Core.Streams` provides byte streams, UTF-8 text readers and writers, and lazy sequence operations. Choose the stream type based on where data comes from and whether you need to work with bytes or text.

| Type | Use |
|---|---|
| `MemoryStream` | Read and write in memory. Create an empty stream with `New()` or initialize it with `FromText(Text)`. |
| `FileStream` | Open a file with `New(Path, Mode)`. Modes are `read`, `write`, `readwrite`, and `append`. The `write` mode truncates an existing file. |
| `TextReader` | Read UTF-8 text with `ReadLine()` or `ReadAll()`. Use `EndOfStream` to distinguish a blank line from the end. |
| `TextWriter` | Write UTF-8 text and flush or close the writer. |

Byte streams expose `Read`, `Write`, `Seek`, `Position`, and `Length`. `Read` can return fewer bytes than requested at the end of the stream. Import `Bytes` from `Core.Types` for binary data. Text reads decode UTF-8 and raise on invalid input.

## `MemoryStream` component

### `MemoryStream.New(): MemoryStream`

Create an empty, readable and writable byte buffer positioned at zero. Use it to compose readers or writers without opening a file.

### `MemoryStream.FromText(Text: String): MemoryStream`

Encode `Text` as UTF-8 and return a stream positioned at the start of those bytes. The stream length is a byte count and can differ from the length of the input string.

### `MemoryStream.ToText(): String`

Decode the complete buffer as UTF-8, not just the portion after the current position. Invalid UTF-8 raises.

## `FileStream` component

### `FileStream.New(Path: String[, Mode: String]): FileStream`

Open the file at `Path`. Relative paths are resolved from the process working directory. Opening failures and invalid modes raise.

| Mode | Behavior |
|---|---|
| `read` | Default. Open an existing file for reading. |
| `write` | Create or truncate the file. Do not select this mode to preserve the existing contents. |
| `readwrite` | Open an existing file for reading and writing without truncation. |
| `append` | Open or create the file and start at its end. This sets the initial position rather than preventing later seeks. |

## Members shared by `MemoryStream` and `FileStream`

### `Read(Count: LongInteger): Bytes`

Read at most `Count` bytes at the current position and advance by the number returned. A negative count raises. A short read is possible near EOF. An empty buffer at EOF is a normal result.

### `Write(Bytes: Bytes): LongInteger`

Write the bytes at the current position and return the number written. Close the stream only after all operations that use it are complete.

### `ReadText([Count: LongInteger]): String`

Decode UTF-8 from the current position. Omitting `Count` reads the remaining text. A text count does not measure UTF-8 bytes. `WriteText(Text: String): LongInteger` encodes and writes the text at the current position and returns the number of bytes written.

### `Seek(Position: LongInteger): LongInteger`

Move to an absolute, zero-based byte position. Return the resulting position. A negative position raises. Use `Seek(0)` when switching from writing a buffer to reading it from the start.

### `Position: LongInteger` and `Length: LongInteger`

Read-only byte counts for the current cursor and the total size respectively. Use `Seek` to change the cursor.

### `Flush()` and `Close()`

`Flush()` checks that the stream is open. The current implementation does not force data to disk, so it is not a durability guarantee. `Close()` releases the stream and can be called again after closing. Reading or writing a closed stream raises. Close it in `finally` so a failed read or write does not skip cleanup.

## Example: write bytes and read them back

```topaz
use Core.Streams(MemoryStream);
use Core.Types(Bytes);

var Buffer: Bytes;
Buffer.Add(0);
Buffer.Add(255);
var Data := MemoryStream.New();
try
  PrintLine(Data.Write(Buffer));
  Data.Seek(0);
  var ReadBack := Data.Read(10);
  PrintLine(ReadBack.Size());
  PrintLine(ReadBack[1]);
  PrintLine(Data.Read(1).Size());
finally
  Data.Close();
end;
```

The output is `2`, `2`, `255`, and `0`. The first read asks for ten bytes but only two remain. The next read is at EOF. These are binary values, not UTF-8 text.

## `TextReader` component

### `TextReader.New(Stream[, LeaveOpen: Boolean]): TextReader`

Wrap a `MemoryStream` or `FileStream` at its current position. With `LeaveOpen` set to `true`, closing the reader leaves the source usable. Otherwise closing the reader closes its source. Use `true` when you intend to seek or reuse the source after reading.

### `TextReader.ReadLine(): String`

Read the next UTF-8 line without its line terminator. An empty line is returned as `''`. An unterminated final line is still a line. A call at EOF raises, so test `EndOfStream` before reading.

### `TextReader.ReadAll(): String`

Decode the remaining content and advance to EOF. `ReadText(Count: LongInteger): String` reads a bounded amount of text instead. Invalid UTF-8 raises.

### `TextReader.Position: LongInteger` and `TextReader.EndOfStream: Boolean`

Read-only properties reporting the current byte position and whether the reader has reached the end of its source.

### `TextReader.Lines([LeaveOpen: Boolean])`

Return a lazy sequence of lines. The sequence reads from the current cursor as it is consumed. See [Arrays and Lazy Sequences](../data-and-collections/sequences.md) for the single-use pipeline rules.

### `TextReader.Close()`

Release the reader and close the underlying stream unless the reader was configured to leave it open.

## `TextWriter` component

### `TextWriter.New(Stream[, LeaveOpen: Boolean]): TextWriter`

Wrap a writable stream at its current position. Pass `true` to leave the underlying stream open after closing the writer.

### `TextWriter.WriteText(Text: String): LongInteger`

Encode and write text as UTF-8. Return the byte count without adding a line terminator. Include a terminator explicitly when the output format requires one.

### `TextWriter.Flush()` and `TextWriter.Close()`

`Flush()` uses the same open-stream check as the byte stream method. Use `Close()` when finished. If `LeaveOpen` is `true`, close the source yourself when no other operation needs it.

## Example: distinguish a blank line from EOF

```topaz
use Core.Streams(MemoryStream, TextReader);

var Source := MemoryStream.FromText('first' + #10 + #10 + 'last');
try
  var Reader := TextReader.New(Source, true);
  try
    while not Reader.EndOfStream do
      PrintLine('[', Reader.ReadLine(), ']');
  finally
    Reader.Close();
  end;
finally
  Source.Close();
end;
```

The output is `[first]`, `[]`, and `[last]`, each on its own line. Passing `true` for `LeaveOpen` gives the caller responsibility for closing the underlying stream. Use `finally` when a stream must be closed even if reading or writing fails.

## Lazy sequences

`Range`, `Generate`, and `Iterate` in `Core.Streams` produce sequences for later consumption. Array `Stream()` and `TextReader.Lines()` are entry points for processing existing data. These sequence streams are distinct from byte streams. Bound an unending sequence before materializing it with an operation such as `ToArray()`.

See [Arrays and Lazy Sequences](../data-and-collections/sequences.md) for stage behavior and pipeline lifetime. See [CSV](../data-and-collections/csv.md) for reading and writing records over a text stream.