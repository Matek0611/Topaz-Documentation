---
description: Programs read data from files, move bytes through streams and talk to a person through the console or a terminal screen.
icon: material/folder-open-outline
tags:
    - Standard Library
    - Core Library
    - IO
---

# Files, Streams, and Console

Programs read data from files, move bytes through streams and talk to a person through the console or a terminal screen. These pages cover each of them.

## Reference

| Page | Module | Use it to |
|---|---|---|
| [Files and folders](files.md) | `Core.IO` | Read and write small text files, copy, move and delete, list folders and build paths. |
| [Streams](streams.md) | `Core.Streams` | Read and write bytes or text in pieces, with explicit positions. |
| [Console](console.md) | Global functions | Print values and read standard input. |
| [Terminal UI](terminal.md) | `Core.TUI` | Draw a screen, read keys and mouse input in a terminal. |

## Choose an approach

- **A small text file:** `ReadText` and `WriteText` read or write the whole file in one call.
- **A large file or binary data:** open a stream and read it in pieces.
- **A short message or a prompt:** `PrintLine` and `ScanLine`.
- **A full-screen text application:** the terminal UI.

```topaz
use Core.IO(WriteText, ReadText, Remove);

WriteText('notes.txt', 'first line');
PrintLine(ReadText('notes.txt'));
Remove('notes.txt');
```

```text
first line
```

## See also

- [Processes and system information](../operating-system-services/index.md).
