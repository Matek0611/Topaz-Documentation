---
description: A terminal screen control with colors, mouse reporting and scrollback.
tags:
    - Standard Library
    - GUI
---

# Crystal Terminal

`CrystalTerminal` from `Crystal.Terminal` is a VT100/xterm terminal screen with colors, cursor control, the alternate screen, mouse reporting and scrollback. It does not start a program itself. Pass output to `Feed()`, and write what `OnInput` receives back to the program. Run the program with [`Core.OS.StartTerminal`](../../core-library/operating-system-services/index.md#run-a-program-in-a-pseudo-terminal).

```topaz
use Crystal.Terminal(CrystalTerminal);

var Screen := CrystalTerminal();
Screen.SetScreenSize(40, 5);
Screen.Feed('hello' + #13 + #10 + #27 + '[31mred' + #27 + '[0m');

PrintLine(Screen.Columns, 'x', Screen.Rows);
PrintLine(Screen.PlainText());
```

The output is `40x5`, `hello` and `red`. No window opens. Add the control to a window to show the screen.

## Members

| Member | Behavior |
|---|---|
| `Feed(Text)` | Interprets program output. |
| `OnInput`, `OnResize` | Called with the text the user types, and when the size in columns and rows changes. |
| `SetScreenSize(Columns, Rows)` | Sets the size. The minimum is 8 by 2. |
| `Columns`, `Rows`, `CursorColumn`, `CursorRow`, `InAlternateScreen` | Read the screen state. |
| `PlainText()`, `SelectedText()`, `SelectAll()`, `Paste(Text)`, `Clear()` | Work with the content. |
| `FontName`, `FontSize`, `LineSpacing`, `Scheme`, `Background`, `Foreground` | Appearance. |
| `ReadOnly`, `CopyOnSelect`, `HistoryLimit`, `ConvertLineFeeds` | Behavior. |
