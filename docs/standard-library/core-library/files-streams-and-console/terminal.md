---
icon: material/console
tags:
    - Standard Library
    - Core Library
---

# Core.TUI

`Core.TUI` is the built-in terminal drawing and input module. Use it in an interactive terminal. The `--tui` command-line option starts the terminal IDE and is not required for scripts. Most applications can use the [`TUI.Screen` package](../../preinstalled-packages/tui.md) instead of passing raw colors, styles, and event codes.

## Session and drawing functions

Coordinates are zero-based, with `(0, 0)` in the upper-left corner. Dimensions are measured in cells. All listed arguments are required.

| Function | Contract |
|---|---|
| `Open(): Boolean` | Starts a terminal session in raw mode. Returns `true` when the call completes, not a feature-support indication. |
| `Close(): Boolean` | Ends the session and restores terminal mode. Returns `true` even when no session was open. The previous screen contents are not restored. |
| `Width(): LongInteger`, `Height(): LongInteger` | Return the current dimensions, or `0` with no open session. |
| `Clear(Background): Boolean` | Clears the drawing buffer to the specified background color. |
| `Put(X, Y, Text, Foreground, Background, Styles): Boolean` | Writes text beginning at a cell. An empty string changes nothing. |
| `Fill(X, Y, Width, Height, Char, Foreground, Background): Boolean` | Fills a rectangle using the first character of `Char`. An empty string uses a space. |
| `Box(X, Y, Width, Height, Line, Foreground, Background): Boolean` | Draws a bordered rectangle. An out-of-range line code selects the single-line border. |
| `Cursor(X, Y): Boolean` | Sets the cursor position for the next presentation. |
| `Present(): Boolean` | Writes the buffered frame to the terminal. |

The drawing, cursor, and presentation calls return `false` if no session is open. Use color code `0` for terminal defaults. Codes `1` through `256` select palette indices `0` through `255`. For RGB, use `16777216 + Red * 65536 + Green * 256 + Blue` with channel values from `0` through `255`. Use `0` for no style flags and `1` for the single-line border. See the [wrapper constants](../../preinstalled-packages/tui.md#colors-styles-and-borders) for the other styles and borders.

## Poll for input

`Poll(Timeout): array of String` returns `[]` if no event was reported or no terminal session is open. Otherwise it returns `[kind, key, shift, x, y, buttons, wheel]` as seven decimal strings. Read the kind before using the remaining fields. For example, a resize has kind `'8'` and places the new width and height in `x` and `y`.

Pass `-1` to wait indefinitely, `0` for a short poll, or a positive timeout in milliseconds. Consult the [event field and kind tables](../../preinstalled-packages/tui.md#read-input-and-resize-events) for the numeric meanings. The wrapper converts each string to an integer.

## Example: display a terminal status

```topaz
use Core.TUI(Open, Close, Clear, Put, Present, Poll);

Open();
try
  Clear(0);
  Put(0, 0, 'Siedlce: system gotowy', 0, 0, 0);
  Present();
  Poll(3000);
finally
  Close();
end;
```

In an interactive terminal, the status appears until an event arrives or the poll times out. `finally` closes the terminal session even if drawing raises an exception. See the [terminal compatibility table](../../preinstalled-packages/tui.md#platform-compatibility) for backend requirements.
