---
icon: material/console
tags:
    - Standard Library
    - Terminal UI
---

# Terminal User Interfaces

Use `TUI.Screen` to draw in a terminal and read keyboard, mouse, and resize events. It is a preinstalled package that wraps the interpreter's built-in `Core.TUI` module. Import it with `use TUI.Screen(...)`. The `--tui` command-line flag opens the interactive Topaz IDE. It is not required to run a terminal UI script.

## Open, draw, and close

Run the program in an interactive terminal, not with standard input or output redirected to a file. `Open()` puts the terminal into raw mode and clears the display. Pair a successful `Open()` with `Close()` in `finally`. `Close()` clears the display, shows the cursor, and restores terminal mode. It does not restore the previous screen contents.

### Screen members

Coordinates are zero-based, with `(0, 0)` at the top left. Dimensions are measured in terminal cells, not pixels. Drawing changes the off-screen buffer. Call `Present()` after assembling the frame.

| Member | Description |
|---|---|
| `Open(): Boolean` | Initializes the terminal session. The current native implementation returns `true` when the call completes and does not use this flag to check whether the terminal supports a particular feature. |
| `Close(): Boolean` | Ends the active terminal session and restores terminal mode. Returns `true` even if there is no active session. |
| `Width(): Integer`, `Height(): Integer` | Return the current width and height in cells. |
| `Clear(Background = COLOR_DEFAULT): Boolean` | Clears the buffer with the given background color. |
| `Put(X, Y, Text, Foreground = COLOR_DEFAULT, Background = COLOR_DEFAULT, Styles = 0): Boolean` | Writes text starting at a cell. |
| `Fill(X, Y, Width, Height, Char = ' ', Foreground = COLOR_DEFAULT, Background = COLOR_DEFAULT): Boolean` | Fills a rectangle with one character. |
| `Box(X, Y, Width, Height, Line = LINE_SINGLE, Foreground = COLOR_DEFAULT, Background = COLOR_DEFAULT): Boolean` | Draws a border around a rectangle of the given dimensions in cells. |
| `Cursor(X, Y): Boolean` | Sets the cursor position for presentation. |
| `Present(): Boolean` | Flushes changed cells to the terminal. |

These are the wrapper signatures. When using [`Core.TUI`](../core-library/files-streams-and-console/terminal.md) directly, pass all drawing arguments explicitly and expect strings from `Core.TUI.Poll()`.

### Colors, styles, and borders

| Helper or constant | Description |
|---|---|
| `COLOR_DEFAULT` | Selects the terminal's default foreground or background. |
| `Indexed(Index): Integer` | Selects palette index `0` through `255`. The index is not the encoded color. Use `Indexed(0)` for palette entry zero. |
| `Rgb(Red, Green, Blue): Integer` | Encodes an RGB color. Supply one integer from `0` to `255` for each channel. |
| `STYLE_BOLD`, `STYLE_ITALIC`, `STYLE_FAINT`, `STYLE_UNDERLINE`, `STYLE_STRIKE`, `STYLE_OVERLINE`, `STYLE_BLINK` | Flags for `Put()`. Combine distinct flags with bitwise OR. Use `0` for no style flags. |
| `LINE_SIMPLE`, `LINE_SINGLE`, `LINE_ROUNDED`, `LINE_HEAVY`, `LINE_DASHED`, `LINE_DASHED_HEAVY`, `LINE_DOUBLE` | Choose one border style for `Box()`. |

Colors, text styles, border glyphs, and mouse reporting depend on the terminal.

## Read input and resize events

`Poll(TimeoutMs): array of Integer` returns an empty array when there is no event, or seven integer fields in the following order. Pass `-1` to wait indefinitely, `0` for a short poll without requesting a wait, or a positive timeout in milliseconds. The terminal checks input in short intervals, so the timeout is not a precise scheduling deadline.

| Index | Field | Description |
|---|---|---|
| `0` | `kind` | Event kind. Check this before reading kind-specific fields. |
| `1` | `key` | Key code for a key event. Do not treat every code as a Unicode character. |
| `2` | `shift` | Modifier flags: `SHIFT_SHIFT` (`1`), `SHIFT_CTRL` (`2`), and `SHIFT_ALT` (`4`). |
| `3`, `4` | `x`, `y` | Mouse coordinates for mouse events. For a resize, these hold the new width and height. |
| `5` | `buttons` | Button state for mouse events. |
| `6` | `wheel` | Wheel code for a wheel event. It is not a signed scroll distance. |

| Kind | Value | Meaning |
|---|---:|---|
| `EVENT_KEY` | `1` | A key was reported. |
| `EVENT_SHIFT` | `2` | The modifier state changed. |
| `EVENT_MOUSE_DOWN`, `EVENT_MOUSE_UP` | `3`, `4` | A mouse button was pressed or released. |
| `EVENT_MOUSE_MOVE`, `EVENT_MOUSE_WHEEL`, `EVENT_MOUSE_DOUBLE` | `5`, `6`, `7` | The terminal reported movement, wheel activity, or a double click. |
| `EVENT_RESIZE` | `8` | The terminal dimensions changed. Read the new size and redraw the complete frame. |

Check `Size()` rather than comparing the first field with `EVENT_NONE`. If there is no event, there is no first field.

### Example: redraw a departures board

```topaz
use TUI.Screen(Open, Close, Clear, Put, Present, Poll, Width, Height,
  STYLE_BOLD, EVENT_KEY, EVENT_RESIZE);

function DrawBoard();
  Clear();
  if Width() >= 24 and Height() >= 4 then begin
    Put(1, 0, 'Odjazdy z Siedlec', 0, 0, STYLE_BOLD);
    Put(1, 1, '08:15  Warszawa');
    Put(1, 2, '09:30  Łuków');
    Put(1, 3, 'q or Esc: quit');
  end
  else Put(0, 0, 'Resize or press q');
  Present();
end;

Open();
try
  DrawBoard();
  while true do begin
    var Input := Poll(-1);
    if Input.Size() = 0 then continue;
    if Input[0] = EVENT_RESIZE then DrawBoard();
    if Input[0] = EVENT_KEY then begin
      if (Input[1] = 113) or (Input[1] = 27) then break;
    end;
  end;
finally
  Close();
end;
```

In a terminal at least 24 cells wide and 4 cells high, the board shows two departures. Resize the terminal to see the layout update. Press lowercase `q` or Escape to exit.

## Platform compatibility

This table describes the terminal backends in the current interpreter source. It does not guarantee feature parity across terminal emulators.

:::compatibility
{
  "Windows": [{"feature": "Terminal drawing and input", "support": "partial", "version": "Interactive Windows console"}],
  "macOS": [{"feature": "Terminal drawing and input", "support": "partial", "version": "Interactive terminal with escape-sequence support"}],
  "Linux": [{"feature": "Terminal drawing and input", "support": "partial", "version": "Interactive terminal with escape-sequence support"}]
}
:::
