---
description: Read and write delimited text files.
tags:
    - Standard Library
    - Core Library
---

# CSV

`Core.Csv` reads and writes delimited records over [streams](../files-streams-and-console/streams.md). Use `Dialect.New()` to configure delimiters, quoting, line endings, and whether the first record contains headers. A reader exposes headers separately through `Header`. Use `ReadRow()` to advance, then read `Row` and its fields. A writer accepts an array of strings through `WriteRow()`.

## `Dialect` component

### `Dialect.New(): Dialect`

Create a format configuration with a comma delimiter, double quotes for quoting and escaping, CRLF output, and no header. Set the properties before opening a reader or writer. Each constructor takes the settings from the dialect at that time.

| Property | Behavior |
|---|---|
| `Delimiter: String` | Separates fields in a record. |
| `Quote: String`, `Escape: String` | Control quoting and escaping within fields. |
| `NewLine: String` | Controls the record separator emitted by the writer. |
| `HasHeader: Boolean` | Tells the reader to take the first record as a header rather than a data row. It does not generate headers when writing. |
| `MaxFieldLength: LongInteger`, `MaxRecordLength: LongInteger` | Limit the size of fields and records. An oversized value raises. |

## `Reader` component

### `Reader.New(Stream, Dialect, LeaveOpen): Reader`

Read CSV from the current position of a stream. When `Dialect.HasHeader` is `true`, this constructor consumes the header before the first `ReadRow` call. Duplicate header names raise. Pass `true` for `LeaveOpen` when the caller needs to reuse or close the stream separately.

### `Reader.ReadRow(): Boolean`

Advance to the next data record. Return `true` when a row is available or `false` at end of input. Malformed quoted input raises rather than reporting EOF.

### `Reader.Header: array of String`

Read-only array of header values. It is separate from the current data row.

### `Reader.Row: Row`

Read-only snapshot of the current data record. Access it only after `ReadRow` returns `true`. It raises before the first successful read and after EOF. A snapshot already obtained remains available when the reader advances.

### `Reader.Close()`

Release the reader and close the underlying stream unless `LeaveOpen` was set.

## `Row` component

Use `Row[Index]` to read a field by zero-based index. Read `Count: LongInteger` for the number of fields and `Fields: array of String` for all the field values. Empty fields remain present as empty strings. The row does not interpret field contents as numbers or dates.

## `Writer` component

### `Writer.New(Stream, Dialect, LeaveOpen): Writer`

Write records to a stream using the selected dialect. Pass `true` for `LeaveOpen` if you intend to seek or read the stream after closing the writer.

### `Writer.WriteRow(Fields[, MitigateFormula: Boolean])`

Write one complete record from a `Row` or an array of strings. The writer quotes fields as required by the dialect. To produce a header, write it explicitly as the first record. Under the configured size limits, an oversized record raises before partial record output is written.

`MitigateFormula` defaults to `false`. When `true`, the writer prefixes a single quote to fields whose first character after leading ASCII whitespace or control characters is `=`, `+`, `-`, or `@`. This changes the exported field. Use it deliberately when targeting a spreadsheet rather than assuming ordinary CSV quoting prevents formula evaluation.

### `Writer.Close()`

Release the writer and close the stream unless `LeaveOpen` was set.

## Read a header and a data record

```topaz
use Core.Streams(MemoryStream);
use Core.Csv(Dialect, Reader);

var Format := Dialect.New();
Format.HasHeader := true;
var Source := MemoryStream.FromText('city,quantity' + #10 + 'Lublin,3');
try
  var Input := Reader.New(Source, Format, true);
  try
    PrintLine(Input.Header[1]);
    if Input.ReadRow() then
      PrintLine(Input.Row[0], ': ', Input.Row[1]);
  finally
    Input.Close();
  end;
finally
  Source.Close();
end;
```

The script prints `quantity` and `Lublin: 3`. Field values are strings, so convert a quantity separately before using it in arithmetic. Do not replace the reader with a line split and comma split. A quoted field can contain a delimiter or a newline.

Set `MaxFieldLength` and `MaxRecordLength` on the dialect when your input contract requires size limits.

## Round-trip a multiline field

```topaz
use Core.Streams(MemoryStream);
use Core.Csv(Dialect, Reader, Writer);

var Data := MemoryStream.New();
try
  var Format := Dialect.New();
  var Output := Writer.New(Data, Format, true);
  try
    Output.WriteRow(['left,right' + #10 + 'next line', '']);
  finally
    Output.Close();
  end;
  Data.Seek(0);
  var Input := Reader.New(Data, Format, true);
  try
    if Input.ReadRow() then begin
      PrintLine(Input.Row.Count);
      PrintLine(Input.Row[0]);
      PrintLine(Input.Row[1] = '');
    end;
    PrintLine(Input.ReadRow());
  finally
    Input.Close();
  end;
finally
  Data.Close();
end;
```

The output is `2`, `left,right`, `next line`, `true`, and `false`, each on its own line. The line break belongs to the first field. The `true` confirms that the last field was preserved as empty. The `false` confirms end of input.
