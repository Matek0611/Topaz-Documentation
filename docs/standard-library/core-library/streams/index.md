---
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

See [Arrays and Lazy Sequences](sequences.md) for stage behavior and pipeline lifetime. See [CSV](../csv.md) for reading and writing records over a text stream.