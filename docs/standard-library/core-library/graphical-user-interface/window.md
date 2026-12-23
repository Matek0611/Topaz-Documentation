---
description: Create a window and control its title, size, position and appearance.
tags:
    - Standard Library
    - Core Library
    - GUI
---

# GUI Window

`Core.GUI.Window` is a top-level container. Create it with `Window()`, set `Title`, and attach the root content with `AddElement`. Use `Center()` to request centered positioning and `Show()` to display the window.

## Properties

| Member | Type | Behavior |
|---|---|---|
| `Title` | `String` | The caption presented by the desktop. |
| `Resizeable` | `Boolean` | Whether the user can resize the window. The API spells this property `Resizeable`. |
| `Focusable` | `Boolean` | Whether the window can receive focus. Leave enabled for a window with keyboard input. A hint or tool popup must not be focusable. |
| `MinWidth`, `MinHeight` | `LongInteger` | The smallest size the user can give the window. A smaller window grows to it. `0` means no minimum. |
| `FullScreen` | `Boolean` | Whether the window covers the whole screen without its frame. |
| `MousePosition` | map | Read-only pointer position in the window, with the keys `X` and `Y`. |
| `TopMost` | `Boolean` | Requests placement above ordinary windows. Reserve it for windows that should stay visible without repeatedly stealing focus. |
| `PPI` | `SmallNatural` | Read-only display scaling value on a 96-PPI baseline. Whether it tracks the current monitor depends on the [desktop backend](#display-scaling-dpi). |
| `Opacity` | `Byte` | Whole-window opacity from `0` (invisible) to `255` (opaque, the default). |
| `Color` | `Color` | The window's background color, written as a `$RRGGBBAA` literal. |
| `Titlebar` | options map | Title bar appearance. Keys: `Visible` (`Boolean`), `Color` (`Color`), and `Buttons` (`String`). See [Title bar](#title-bar). |
| `Border` | options map | Border appearance. Keys: `Visible` (`Boolean`), `Color` (`Color`), and `Style` (`String`). See [Border](#border). |
| `Effects` | options map | Desktop visual effects. Reading it returns every effect with its current state. See [Effects](#effects). |
| `Icon`, `IconImage` | `String`, `Graphic` | Set the window icon from a path or a `Graphic`. |
| `Menu` | menu | Accesses the window's menu bar. A `ContextMenu` instead opens at a control or tray icon. |
| `Events` | events | Registers window-specific callbacks. For example, attach a `Resized` callback to respond to a size change. |
| `Modal` | `Boolean` | Makes the window modal. Set it before showing a dialog window. |
| `TouchMode` | text | `'Simple'` (the default) raises `Gesture` events. `'Advanced'` raises `Touch` events with the raw touch points. See [Touch and gestures](events.md#touch-and-gestures). |

Assign an options map with only the keys you want to change. For `Effects` and `Border`, keys you leave out keep their current value. Key names are not case-sensitive.

## Methods

| Signature | Behavior |
|---|---|
| `Resize(Width, Height)` | Requests a new size. Both values must be positive. Set the initial size before showing the window. |
| `Center([RelativeToParent])` | Centers the window. Omit the Boolean to use the normal screen-relative behavior. |
| `CenterOnMonitor(Mode)` | Centers the window on a monitor. Use `'active'` for the monitor with the active window or `'cursor'` for the monitor under the pointer. Any other value selects the primary monitor. |
| `AddElement(Component)` | Attaches a visual component to the window. `RemoveElement(Component)` detaches it. Give the attached root the layout settings that its content needs. |
| `Show()` | Makes the window visible. Does not run the event loop. |
| `Hide()` | Hides the window so it can be shown again without rebuilding its contents. |
| `IsActive()` | Reports whether the window is the active one. |
| `Minimize()` | Minimizes the window. |
| `ToggleZoom()`, `IsZoomed()` | Switches between the zoomed (maximized) and normal size, and reports which one is active. |
| `ToggleFullScreen()` | Enters or leaves full screen. |
| `BeginMove()` | Starts a window drag. Call it from a mouse-down handler on your own title bar. |
| `SetTitlebarHeight(Height)`, `SetTitlebarCaption(Show, Right)`, `SetCaptionAreas(Areas)`, `TitlebarMetrics(Compact)` | Support for drawing your own title bar. Use [`CrystalTitleBar`](../../preinstalled-packages/crystal/title-bar.md) instead of calling them directly. |
| `FadeIn(Duration)` | Shows the window with a fade-in animation of the given length. |
| `SetAnimationOpacity(Value)` | Sets the opacity used by an animation, from `0` to `255`. Other values raise an error. This is separate from `Opacity`. |
| `ShowAtScreen(X, Y, AtPointer)` | Shows the window at screen coordinates. |
| `ShowRelative(Anchor, X, Y, AlternateX, AlternateY)` | Shows the window next to a control, such as a popup under a button. The alternate offsets are used when the first position would leave the screen. |
| `ShowHintRelative(...)`, `ShowToolRelative(...)` | Same arguments as `ShowRelative`, for a passive hint or a clickable tool popup. The window must not be `Focusable`, otherwise an error is raised. |
| `MeasureTextWidth(Text, Size)` | Returns the width the text would take at the given size. |
| `HasVisibleText(Text)` | Reports whether the text contains anything other than spaces and control characters. |
| `NavigationKey(Key)` | Converts a key code of the current system to a common one: `13` Enter, `27` Escape, `32` Space, and `37` to `40` for the arrow keys. Returns `0` for other keys. |
| `SendNativeMessage(Message, Param1[, Param2, Param3])` | Sends a message to the native window and returns its result. The meaning of the values depends on the operating system. |
| `Close()` | Closes this window. The `CloseQuery` event can prevent it. Other windows stay open, and the application ends when its last visible window closes. |
| `Dispose()` | Releases that window's native resources. Do not use the disposed window as though it were merely hidden. |
| `BeginUpdate()`, `EndUpdate()` | Batch changes to a window. Pair calls with `try` and `finally` so a failure in the middle does not leave updating suspended. |

## Lay out the window contents

Set the initial window size with `Resize`, then attach a root `Panel` with `Width` and `Height` both set to `'100%'` to fill the window's client area. Add controls to that panel rather than directly to the window. The [layout mode](components.md#lay-out-children) belongs to the panel, so you can nest flex and grid panels without changing the window itself.

### Example: fixed header and scrolling content

The root is a flex column. Its header keeps a height of `32` because it cannot shrink. The `ScrollView` has a starting height of zero (`FlexBasis: 0`) and takes the remaining height (`FlexGrow: 1`). The rows inside the viewport are stacked independently: resizing the window changes how many rows are visible, not the height of each row. Scrolling moves the rows but leaves the header in place.

```topaz
use Core.GUI(Window, Panel, ScrollView, TextLabel, Application as App);

var MainWindow := Window();
MainWindow.Title := 'Activity log';
MainWindow.Resize(480, 320);

var Root := Panel();
Root.Update(#['Width': '100%', 'Height': '100%', 'Padding': 12,
  'Display': 'flex', 'FlexDirection': 'column', 'Gap': 8]);

var Header := TextLabel();
Header.Text := 'Recent activity';
Header.Update(#['Height': 32, 'FlexShrink': 0]);
Root.AddChild(Header);

var View := ScrollView();
View.Update(#['FlexBasis': 0, 'FlexGrow': 1]);
for var I := 1..30 do begin
  var Row := TextLabel();
  Row.Text := 'Entry ' + String(I);
  Row.Update(#['Height': 24]);
  View.AddChild(Row);
end;
Root.AddChild(View);

MainWindow.AddElement(Root);
MainWindow.Show();
App.Run();
```

If a child does not fill the space you expected, first check whether the parent has a known size on that axis. In a flex column, give the viewport `FlexGrow` rather than `Height: '100%'`: the latter requests the parent's full content height, not the space left after the header. Configure [scrollbar appearance](components.md#scrollbars) on the `ScrollView`, not on the window.

## Display scaling (DPI)

Use logical units for window sizes, control sizes, and padding. For example, call `Resize(480, 320)` at both 100% and 150% scaling. Do not multiply those sizes by `PPI / 96`: the desktop backend handles the conversion to display pixels. `Window.PPI` is not a measurement of the display's physical pixel density.

| Backend | How scaling works | What `Window.PPI` reports |
|---|---|---|
| Windows (Win32) | Topaz requests per-monitor DPI awareness v2. It scales window geometry and Direct2D drawing using the window's DPI. On `WM_DPICHANGED`, Topaz updates the DPI, schedules a repaint, and recalculates layout. It applies the OS-suggested window bounds to popups, not to ordinary top-level windows. | The window's current DPI, read from Win32 at creation and updated when Windows reports a change. For example, 100% is `96`, 150% is `144`, and 200% is `192`. |
| macOS (Cocoa) | Window geometry is in Cocoa points. Cocoa maps those points to backing pixels on Retina displays. When Topaz needs a backing-pixel conversion for an initialized window, it uses that window's current `backingScaleFactor`. | The main screen's backing scale factor at GUI application initialization, multiplied by `96` and rounded. For example, a 2× main screen gives `192`. The property is not updated when the window moves to a display with a different scale. |
| Linux (GTK 3) | Topaz passes logical sizes to GTK and draws through the Cairo context supplied by GTK. GTK and the desktop handle display scaling. Topaz does not apply its own per-monitor multiplier. | `96`, even if the desktop is scaled. Do not use this value to infer the GTK scale or the number of device pixels. |

On Windows, the `DpiChanged` [event](events.md#choose-an-event) runs after `PPI` has been updated. Ordinary layouts do not need a handler. Use one if you maintain your own scale-dependent assets or want to log the new value:

```topaz
use Core.GUI(Window, Application as App);

var MainWindow := Window();
MainWindow.Title := 'Display scaling';
MainWindow.Resize(480, 320);
MainWindow.Events['DpiChanged'] := ^@VarArgs function(): Boolean;
  PrintLine('New PPI: ', MainWindow.PPI);
  Result := false;
end;

MainWindow.Show();
PrintLine('Initial PPI: ', MainWindow.PPI);
App.Run();
```

Run the example on Windows with two monitors set to different scaling percentages, then move the window between them. The program logs the new PPI when Windows sends a DPI change. The Cocoa and GTK backends do not emit `dpichanged`. On those platforms, test the rendered layout and text at the target desktop scales rather than using `PPI` or that event as a check.

## Appearance

The examples below change only the lines shown. Each one goes between `MainWindow.Title := ...` and `MainWindow.Show()` in this base program, and each screenshot comes from that program running with the extra lines. Window decorations follow the host desktop, so exact shapes and shadows differ by platform.

```topaz
use Core.GUI(Window, Panel, TextLabel, Application as App);

var MainWindow := Window();
MainWindow.Title := 'Window appearance';
// appearance properties go here

var Content := Panel();
Content.Update(#['Display': 'flex', 'FlexDirection': 'column',
  'Padding': 16, 'Width': '100%', 'Height': '100%']);
var Info := TextLabel();
Info.Text := 'Window appearance';
Content.AddChild(Info);
MainWindow.AddElement(Content);
MainWindow.Resize(360, 200);
MainWindow.Show();
App.Run();
```

### Title bar

`Titlebar` takes `Visible`, `Color`, and `Buttons`. `Buttons` is a string with one character for each button to show: `-` for minimize, `+` for zoom or maximize, and `x` for close. Include the full set you want, because characters you omit remove their buttons.

```topaz
MainWindow.Titlebar := #['Color': $2E7D32FF, 'Buttons': 'x'];
```

![A window with a green title bar that has only a close button](../../../assets/images/examples/window-titlebar-color.png){ .screenshot loading=lazy width=360 }

Set `Visible` to `false` to remove the title bar. The user can then no longer move or close the window with it, so provide another way to close it.

```topaz
MainWindow.Titlebar := #['Visible': false];
```

![A window without a title bar](../../../assets/images/examples/window-titlebar-hidden.png){ .screenshot loading=lazy width=372 }

### Border

`Border` takes `Visible`, `Color`, and `Style`. `Style` is one of `'normal'`, `'dialog'`, `'utility'`, or `'plain'`. An unknown style is ignored.

```topaz
MainWindow.Border := #['Style': 'dialog', 'Color': $CC3344FF];
```

![A window using the dialog border style](../../../assets/images/examples/window-border-dialog.png){ .screenshot loading=lazy width=360 }

```topaz
MainWindow.Border := #['Style': 'plain', 'Color': $1F5BBFFF];
```

![A window using the plain border style with no title bar](../../../assets/images/examples/window-border-plain.png){ .screenshot loading=lazy width=360 }

### Color and opacity

`Color` sets the background of the window itself. Controls with their own background draw on top of it.

```topaz
MainWindow.Color := $FFF3D6FF;
```

![A window with a warm cream background](../../../assets/images/examples/window-color.png){ .screenshot loading=lazy width=360 }

`Opacity` makes the whole window, including its title bar and controls, partly transparent. The value is a byte, so `255` is fully opaque and `0` is invisible. The screenshot shows a window at `160` over a plain background color.

```topaz
MainWindow.Opacity := 160;
```

![A semi-transparent window with a plain orange background visible through it](../../../assets/images/examples/window-opacity.png){ .screenshot loading=lazy width=399 }

### Effects

`Effects` turns desktop visual effects on or off. Pass `true` or `false` for each name you want to change. The other effects keep their current value. An unknown name or a value that is not Boolean raises an error.

| Effect | Behavior |
|---|---|
| `Dark` | Uses the dark variant of the window frame. |
| `Shadow` | Draws a shadow around the window. |
| `Blur` | Blurs the content behind the window. |
| `Backdrop` | Uses the desktop's backdrop material behind the window. |
| `TaskbarInvisible` | Keeps the window out of the taskbar. |
| `NoAnimations` | Disables the desktop's open, close, and minimize animations for the window. |

Support for each effect depends on the desktop. An effect the backend does not provide has no visible result.

```topaz
MainWindow.Effects := #['Dark': true];
```

![A window with a dark title bar](../../../assets/images/examples/window-effect-dark.png){ .screenshot loading=lazy width=360 }

```topaz
MainWindow.Effects := #['Backdrop': true, 'Dark': true];
```

![A window with a dark title bar showing the desktop backdrop material](../../../assets/images/examples/window-effect-backdrop.png){ .screenshot loading=lazy width=359 }

Read the property to see every effect at once:

```topaz
var Current := MainWindow.Effects;
PrintLine(Current['Dark']);
```
