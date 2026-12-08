---
tags:
    - Standard Library
    - Core Library
    - IO
    - Development
---

# Basic File Handling

Use `Core.IO` for small UTF-8 text files and filesystem operations. Use [FileStream](../streams/index.md) when you need binary access, explicit positions, or incremental reads.

| Task | `Core.IO` members |
|---|---|
| Read or write text | `ReadText(Path)`, `WriteText(Path, Text)`, `AppendText(Path, Text)` |
| Inspect paths | `Exists(Path)`, `IsDir(Path)`, `Size(Path)`, `Modified(Path)` |
| Enumerate directories | `ListFiles(Path)`, `ListDirs(Path)` |
| Build or inspect path strings | `Join(Left, Right)`, `DirName(Path)`, `FileName(Path)`, `Extension(Path)`, `Absolute(Path)` |
| Get diagnostics | `LastError()` |

`WriteText` replaces the file contents. `AppendText` adds to them. Check the Boolean result and read `LastError()` immediately on failure. A text read can return an empty string for either an empty file or a failure, so check `LastError()` when the distinction matters.

```topaz
use Core.IO(ReadText, LastError);

var Contents := ReadText('notes.txt');
var Problem := LastError();
if Problem <> '' then
  PrintLine('Unable to read notes.txt: ', Problem)
else
  PrintLine(Contents);
```

The script looks for `notes.txt` in the process working directory. Use `Join` instead of embedding a platform-specific separator in a path that combines independently supplied parts.