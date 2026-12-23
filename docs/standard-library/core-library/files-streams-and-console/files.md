---
description: Use Core.IO for small UTF-8 text files and filesystem operations.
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
| `Remove(Path): Boolean` | Removes a file or an empty directory. Returns `false` and sets `LastError()` for a missing path or a directory that still has contents. |
| `RemoveTree(Path): Boolean` | Recursively removes a directory and its contents. The current implementation rejects root paths and can return `true` when the path is not a directory. Use `Remove()` for an individual file. |

Check the Boolean on operations that change the filesystem. `Absolute()` and `Relative()` compute path strings. Neither verifies that the path points to an existing file.

## Reference

### Reading and writing text

```text
ReadText(Path: String): String
WriteText(Path: String, Text: String): Boolean
AppendText(Path: String, Text: String): Boolean
```

Text is read and written as UTF-8. `WriteText` creates the file if it does not exist and replaces its contents if it does. `AppendText` adds to the end. Neither creates missing parent directories. Call `CreateDir` first.

### Inspecting paths

```text
Exists(Path: String): Boolean
IsDir(Path: String): Boolean
Size(Path: String): LongInteger
Modified(Path: String): LongInteger
```

`Exists` is `true` for both files and directories. `IsDir` is `true` only for directories.

### Listing directories

```text
ListFiles(Path: String): array of String
ListDirs(Path: String): array of String
```

Return **names**, not full paths, so combine them with the directory using `Join`. A directory that cannot be read gives an empty array.

### Building and taking apart paths

```text
Join(Left: String, Right: String): String
DirName(Path: String): String
FileName(Path: String): String
Extension(Path: String): String
ChangeExt(Path: String, Ext: String): String
Absolute(Path: String): String
Relative(Path: String, Base: String): String
Separator(): String
```

- `Join` takes exactly **two** arguments and inserts the platform separator. Nest calls to join more parts: `Join(Join(A, B), C)`.
- `DirName`, `FileName` and `Extension` split a path. `Extension` includes the dot. They accept both `/` and the platform separator.
- `ChangeExt` replaces the extension. The dot in `Ext` is optional: `'.md'` and `'md'` give the same result.
- `Absolute` resolves against the working directory. `Relative(Path, Base)` expresses `Path` relative to `Base`.
- `Separator` returns `\` on Windows and `/` elsewhere.

### Diagnostics

```text
LastError(): String
```

The message of the last failed operation, or an empty string. The text comes from the operating system, so its wording and language differ between machines. Show it to people, but do not compare it to a fixed string in code.

### Zip archives

```text
Zip(Path, Archive, Prefix): Boolean
Unzip(Archive, Path): Boolean
```

`Zip` packs a folder into a `.zip` archive. `Prefix` is a folder name placed in front of every entry, or `''` for none. `Unzip` extracts an archive into a folder. Both return `false` when they fail, for example when the archive does not exist. `Unzip` refuses entries with absolute paths or `..`, so an archive cannot write outside the target folder.

```topaz
use Core.IO(Zip, Unzip, CreateDir, WriteText, ReadText, Join, RemoveTree);
use Core.OS(TempDir);

var Root := Join(TempDir(), 'topaz-zip-demo');
RemoveTree(Root);
CreateDir(Join(Root, 'data/sub'));
WriteText(Join(Root, 'data/sub/b.txt'), 'beta');

PrintLine(Zip(Join(Root, 'data'), Join(Root, 'data.zip'), ''));
PrintLine(Unzip(Join(Root, 'data.zip'), Join(Root, 'out')));
PrintLine(ReadText(Join(Root, 'out/sub/b.txt')));
PrintLine(Unzip(Join(Root, 'missing.zip'), Join(Root, 'x')));
RemoveTree(Root);
```

```text
true
true
beta
false
```

## Examples

### Write, append and read a file

```topaz
use Core.IO(WriteText, AppendText, ReadText, Size, Remove);

WriteText('doc_notes.txt', 'first');
AppendText('doc_notes.txt', ' second');
PrintLine(ReadText('doc_notes.txt'));
PrintLine(Size('doc_notes.txt'));
Remove('doc_notes.txt');
```

```text
first second
12
```

### Work with a directory tree

```topaz
use Core.IO(CreateDir, WriteText, CopyFile, Move, ListFiles, ListDirs, Join,
            Exists, IsDir, RemoveTree);

const Root := 'doc_tree';
CreateDir(Join(Root, 'sub'));
WriteText(Join(Root, 'one.txt'), 'hello');
CopyFile(Join(Root, 'one.txt'), Join(Root, 'two.txt'));
PrintLine(ListFiles(Root));
PrintLine(ListDirs(Root));

Move(Join(Root, 'two.txt'), Join(Join(Root, 'sub'), 'three.txt'));
PrintLine(ListFiles(Join(Root, 'sub')));
PrintLine(IsDir(Root), ' ', Exists(Join(Root, 'two.txt')));

PrintLine(RemoveTree(Root), ' ', Exists(Root));
```

```text
[`one.txt`, `two.txt`]
[`sub`]
[`three.txt`]
true false
true false
```

### Split and change a path

```topaz
use Core.IO(DirName, FileName, Extension, ChangeExt);

const Path := 'reports/2026/summary.txt';
PrintLine(DirName(Path));
PrintLine(FileName(Path));
PrintLine(Extension(Path));
PrintLine(ChangeExt(Path, '.md'));
```

```text
reports/2026
summary.txt
.txt
reports/2026/summary.md
```

### Handle a failure

```topaz
use Core.IO(ReadText, WriteText, Remove, LastError);

if not WriteText('missing_folder/file.txt', 'x') then
  PrintLine('write failed');

var Contents := ReadText('does_not_exist.txt');
if (Contents = '') and (LastError() <> '') then
  PrintLine('read failed');

if not Remove('does_not_exist.txt') then
  PrintLine('remove failed');
```

```text
write failed
read failed
remove failed
```

## Common mistakes

- Passing three arguments to `Join`. It accepts two.
- Expecting `ListFiles` to return paths. It returns names.
- Writing a file in a folder that does not exist yet. Create the folder first.
- Comparing `LastError()` with a literal string. The text is localized by the OS.
- Reading a large file with `ReadText`. It loads everything into memory, so use [streams](streams.md) for big or binary data.

## See also

- [Streams](streams.md)
- [Settings storage](../data-and-collections/storage.md)
- [JSON](../data-and-collections/json.md) and [CSV](../data-and-collections/csv.md) for structured files
