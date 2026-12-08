---
tags:
    - Standard Library
    - Core Library
---

# CSV

`Core.Csv` reads and writes delimited records over [streams](streams/index.md). Use `Dialect.New()` to configure delimiters, quoting, line endings, and whether the first record contains headers. A reader exposes headers separately through `Header`. Use `ReadRow()` to advance, then read `Row` and its fields. A writer accepts an array of strings through `WriteRow()`.

```topaz
use Core.Streams(MemoryStream);
use Core.Csv(Dialect, Reader);

var Format := Dialect.New();
Format.HasHeader := true;
var Source := MemoryStream.FromText('name,quantity' + #10 + 'Widget,3');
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

The script prints `quantity` and `Widget: 3`. Field values are strings, so convert a quantity separately before using it in arithmetic. Do not replace the reader with a line split and comma split. A quoted field can contain a delimiter or a newline.

Set `MaxFieldLength` and `MaxRecordLength` on the dialect when your input contract requires size limits. If writing files for spreadsheet software, apply any formula-handling policy separately. CSV quoting preserves field content rather than converting it to a spreadsheet-safe representation.
