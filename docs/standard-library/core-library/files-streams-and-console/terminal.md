---
description: Core.TUI is the built-in terminal drawing, input, and control module.
icon: material/console
tags:
    - Standard Library
    - Core Library
---

# Core.TUI

`Core.TUI` is the built-in terminal drawing, input, and control module. It works in an interactive terminal. Redirected standard input or output may not support interactive behavior. The `--tui` command-line option starts the terminal IDE and is not required by scripts.

The terminal surface is a cell-based drawing buffer. Coordinates start at `(0, 0)` in the upper-left corner. Draw a frame, call `Present()`, then use `Poll()` to receive an event. Native controls use the same surface: call each control's `Draw()` for every frame and pass input events to its `Handle()` method.

## Session and surface

| Function | Contract |
|---|---|
| `Open(): Boolean` | Starts a terminal session. Returns `true` when the call completes. It is not a terminal-capability check. |
| `Close(): Boolean` | Ends the session and restores terminal mode. Returns `true`, including when no session is open. It does not restore previous screen contents. |
| `Width(): LongInteger`, `Height(): LongInteger` | Return the current surface size in cells. |
| `SetSize(Width, Height): Boolean` | Resizes the drawing surface. |
| `SetTheme(Theme): Boolean` | Selects a `TuiTheme`. |
| `Present(): Boolean` | Writes the buffered frame to the terminal. |
| `Snapshot(): String` | Returns the buffer's cell characters as newline-separated rows. It does not present the frame. |

Use `try`/`finally` so `Close()` runs when drawing or event handling fails:

```topaz
use Core.TUI(Open, Close, Clear, Put, Present);

Open();
try
  Clear();
  Put(0, 0, 'Topaz terminal application');
  Present();
finally
  Close();
end;
```

## Drawing

`Rgb(Red, Green, Blue): Color` creates a color from integer channel values in the range `0..255`. The `Color` type is aliased into `Core.TUI`. Omit optional colors to use terminal defaults. Coordinates and dimensions are measured in character cells.

| Function | Contract |
|---|---|
| `Clear([Background]): Boolean` | Fills the surface with spaces and the optional background color. |
| `Put(X, Y, Text[, Foreground, Background, Styles]): Boolean` | Writes text from a cell. Optional `Styles` is an array of `TuiTextStyle`. An empty string changes nothing. |
| `TextBlock(Text, X, Y, Width, Height[, Align, VerticalAlign, Foreground, Background]): Boolean` | Writes text within a rectangle using the specified alignment and layout. |
| `Fill(X, Y, Width, Height[, Char, Foreground, Background]): Boolean` | Fills a rectangle with the first character of `Char`. An empty character uses a space. |
| `Box(X, Y, Width, Height[, Style, Foreground, Background]): Boolean` | Draws a rectangle using a `TuiLineStyle`. |
| `Line(X1, Y1, X2, Y2[, Char, Foreground, Background]): Boolean` | Draws a line between two cell coordinates. |
| `Shadow(X, Y, Width, Height, Color): Boolean` | Draws a shadow for a rectangle. |
| `Cursor(X, Y): Boolean` | Sets the terminal cursor position for the next presentation. |

`TuiTextStyle` values are `Bold`, `Italic`, `Faint`, `Underline`, `Strikethrough`, `Overline`, `Blink`, and `Hidden`. `TuiLineStyle` values are `Single`, `Simple`, `Rounded`, `Heavy`, `Dashed`, `DashedHeavy`, and `Double`. `TuiAlign` has `Left`, `Center`, and `Right`. `TuiVerticalAlign` has `Top`, `Center`, and `Bottom`.

## Events

`Poll(Timeout): TuiEvent` waits for input and returns a typed event object. `Timeout` is in milliseconds: `-1` waits indefinitely, `0` does not wait, and a positive value sets the maximum wait. If the timeout expires without an event, `Kind` is `TuiEventKind.None`.

| `TuiEvent` property | Meaning |
|---|---|
| `Kind: TuiEventKind` | Event kind: `None`, `Key`, `Shift`, `MouseDown`, `MouseUp`, `MouseMove`, `MouseWheel`, `MouseDoubleClick`, `Resize`, `Invalidate`, or `Closed`. Check this before interpreting other fields. |
| `Key: Integer` | Key code for `Key` and `Shift` events. Otherwise `0`. Printable keys are character codes. |
| `Character: String` | Printable character for a `Key` event, or an empty string when the key is not printable. |
| `Shift`, `Ctrl`, `Alt: Boolean` | Modifier state for `Key` and `Shift` events. |
| `X`, `Y: Integer` | Mouse coordinates for mouse events. Otherwise `0`. |
| `Width`, `Height: Integer` | New surface dimensions for a `Resize` event. Otherwise `0`. |
| `Button: Integer` | Mouse-button bit mask for mouse events. Otherwise `0`. |
| `Wheel: Integer` | `-1` for wheel-up, `1` for wheel-down, or `0` when the event is not a wheel event. |

`TuiKey` provides named values for `Backspace`, `Tab`, `Enter`, `Escape`, `Space`, arrow keys, `Delete`, `Home`, `End`, and `F10`. Compare `Character` for printable text and `Key` with `TuiKey` for named keys. Mouse button mask values are available from `TuiMouseButton`: `Left`, `Right`, `Middle`, `Extra1`, and `Extra2`.

## Native controls

Each control is created with cell-based bounds and is drawn explicitly. `TuiControl` members are inherited by the listed controls.

| Type | Constructor and members |
|---|---|
| `TuiLabel` | `New(X, Y, Width, Height, Text)`. Members: `Text`, `Alignment: TuiAlign`. |
| `TuiButton` | `New(X, Y, Width, Height, Text)`. Members: `Text`, read-only `Clicked`. |
| `TuiCheckBox` | `New(X, Y, Width, Height, Text)`. Members: `Text`, `Checked`. |
| `TuiTextBox` | `New(X, Y, Width, Height, Text)`. Members: `Text`. |
| `TuiMemo` | `New(X, Y, Width, Height, Text)`. Members: `Text`. |
| `TuiListView` | `New(X, Y, Width, Height)`. Members: `Add(Item)`, `Clear()`, read-only `Count` and `SelectedItem`, `SelectedIndex`. |
| `TuiProgressBar` | `New(X, Y, Width, Height, Maximum)`. Members: `Value`, `Maximum`. |

| Inherited member | Contract |
|---|---|
| `X`, `Y`, `Width`, `Height` | Read-only control bounds in cells. |
| `Visible`, `Enabled`, `Focused` | Read/write state. |
| `SetBounds(X, Y, Width, Height)` | Changes the control bounds. |
| `Draw()` | Draws the control on the current surface. Call it for each frame that should display the control. |
| `Handle(Event): Boolean` | Gives the event to the control and reports whether it handled it. Forward each polled event to the controls that should respond to it. |

This example shows the input and redraw loop with typed events and controls:

```topaz
use Core.TUI(Open, Close, Clear, Present, Poll, TuiEventKind,
  TuiButton, TuiCheckBox, TuiTextBox);

Open();
try
  var Name := TuiTextBox.New(1, 1, 24, 1, 'Topaz');
  var Enabled := TuiCheckBox.New(1, 3, 18, 1, 'Enabled');
  var Quit := TuiButton.New(1, 5, 12, 1, 'Quit');
  var Running := True;

  while Running do begin
    Clear();
    Name.Draw();
    Enabled.Draw();
    Quit.Draw();
    Present();

    const Input := Poll(-1);
    Name.Handle(Input);
    Enabled.Handle(Input);
    Quit.Handle(Input);
    if Quit.Clicked or
       ((Input.Kind = TuiEventKind.Key) and (Input.Key = 27)) then
      Running := False;
  end;
finally
  Close();
end;
```

## Platform compatibility

`Core.TUI` needs an interactive terminal. Redirected input or output may not support interactive behavior.

:::compatibility
{
  "Windows": [
    {"feature": "Terminal UI", "support": "full", "version": "Windows console"}
  ],
  "macOS": [
    {"feature": "Terminal UI", "support": "full", "version": "POSIX terminal"}
  ],
  "Linux": [
    {"feature": "Terminal UI", "support": "full", "version": "POSIX terminal"}
  ]
}
:::
