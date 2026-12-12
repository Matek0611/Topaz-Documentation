---
tags:
    - Standard Library
    - Core Library
    - IO
---

# Basic File Handling

Use `Core.IO` for small UTF-8 text files and filesystem operations. Use [FileStream](streams.md) when you need binary access, explicit positions, or incremental reads.

| Task | `Core.IO` members |
|---|---|
| Read or write text | `ReadText(Path)`, `WriteText(Path, Text)`, `AppendText(Path, Text)` |
| Inspect paths | `Exists(Path)`, `IsDir(Path)`, `Size(Path)`, `Modified(Path)` |
| Enumerate directories | `ListFiles(Path)`, `ListDirs(Path)` |
| Change files and directories | `CreateDir(Path)`, `CopyFile(From, To)`, `Move(From, To)`, `Remove(Path)`, `RemoveTree(Path)` |
| Build or inspect path strings | `Join(Left, Right)`, `DirName(Path)`, `FileName(Path)`, `Extension(Path)`, `ChangeExt(Path, Ext)`, `Absolute(Path)`, `Relative(Path, Base)`, `Separator()` |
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

## Inspect and change the filesystem

`Size(Path)` reports the file size in bytes. `Modified(Path)` reports the modification time as Unix seconds. Both return `-1` when the lookup fails. Check these values directly rather than assuming every lookup updates `LastError()`.

| Function | Behavior |
|---|---|
| `CreateDir(Path): Boolean` | Creates the directory, including missing parent directories. |
| `CopyFile(From, To): Boolean` | Reads the source into memory and writes it to the destination, replacing existing contents. Use streams for incremental copying of large files. |
| `Move(From, To): Boolean` | Renames or moves a filesystem entry using the host rename operation. Do not assume it copies between filesystems. |
| `Remove(Path): Boolean` | Removes a file or an empty directory. |
| `RemoveTree(Path): Boolean` | Recursively removes a directory and its contents. The current implementation rejects root paths and can return `true` when the path is not a directory. Use `Remove()` for an individual file. |

Check the Boolean on operations that change the filesystem. `Absolute()` and `Relative()` compute path strings. Neither verifies that the path points to an existing file.