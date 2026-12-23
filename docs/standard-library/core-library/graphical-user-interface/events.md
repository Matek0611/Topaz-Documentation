---
description: React to clicks, keys, changes and other events of a control.
tags:
    - Standard Library
    - Core Library
    - GUI
---

# GUI Events

Assign an [anonymous event](../../../language-reference/composition-oriented-programming/events.md) to a key in a component's `Events` map. Use the event name defined by that component. The example installs a `click` handler and triggers it programmatically so the result is observable without entering the event loop.

```topaz
use Core.GUI(Button);

var Count := 0;
var Trigger := Button();
Trigger.Events['Click'] := ^@VarArgs function(): Boolean;
  Count += 1;
  Result := true;
end;

Trigger.Fire('Click');
PrintLine(Count);
```

The output is `1`. `@VarArgs` lets the callback receive arguments supplied by the event source. Do not assume that an application error event and a control click have the same arguments or use the return value in the same way.

## Event names

Event names are written in PascalCase, for example `Click` and `MouseDown`. Matching ignores case, so `'Click'` and `'CLICK'` refer to the same event. Use PascalCase in new code.

### Lifecycle and window

| Event | Raised when |
|---|---|
| `Create` | The element has been created. |
| `Destroy` | The element is being destroyed. |
| `Show` | The element becomes visible. |
| `Hide` | The element is hidden. |
| `CloseQuery` | The user asks to close a window. Return `false` from the handler to keep it open. |
| `HitTest` | The window asks which part of it lies under a point. |
| `DpiChanged` | The window moves to a display with another scale. Windows only. See [Display scaling](window.md#display-scaling-dpi). |

### Size and position

| Event | Raised when |
|---|---|
| `Resizing` | The size is changing, for example while the user drags an edge. |
| `Resized` | The size has changed. |
| `Moving` | The position is changing. |
| `Moved` | The position has changed. |

### Mouse

| Event | Raised when |
|---|---|
| `MouseEnter` | The pointer enters the element. |
| `MouseLeave` | The pointer leaves the element. |
| `MouseMove` | The pointer moves over the element. |
| `MouseDown` | A mouse button is pressed. |
| `MouseUp` | A mouse button is released. |
| `Click` | The element is activated, for example by a primary button click. |
| `DblClick` | The element is double-clicked. |
| `Wheel` | The wheel or a trackpad scrolls. Read `DeltaX` and `DeltaY`. |
| `ContextMenu` | The user asks for a context menu. |

### Keyboard and focus

| Event | Raised when |
|---|---|
| `KeyDown` | A key is pressed. Read `Key` and the modifier flags. |
| `KeyUp` | A key is released. |
| `Char` | A key press produced text. Read `Text`. |
| `Focus` | The element receives keyboard focus. |
| `Blur` | The element loses keyboard focus. |

### Touch

| Event | Raised when |
|---|---|
| `Touch` | Fingers touch, move on or leave the screen. |
| `Gesture` | The system recognizes a gesture such as a pan, zoom, rotate or double tap. |

See [Touch and gestures](#touch-and-gestures) for what the current interpreter supports.

### Values and selection

| Event | Raised when |
|---|---|
| `Change` | The value of an editable or numeric control changed. Read `Text` or `Value` from the control. |
| `Input` | The user is typing or dragging, before the value is committed. |
| `Select` | The selection changed in a `ComboBox`, `ListBox`, `ListView` or `TreeView`. Read `SelectedIndex`. |
| `Scroll` | A scrollable element scrolled. |

### Drawing and animation

| Event | Raised when |
|---|---|
| `BeforePaint` | Painting is about to start. |
| `Paint` | The element needs to be drawn. |
| `AfterPaint` | Painting has finished. |
| `DrawItem` | An owner-drawn `ComboBox` item needs drawing. The details include `Canvas`, `Index` and `Selected`. |
| `AnimationFrame` | An animation advances by one frame. |
| `AnimationEnd` | An [animation](animations.md) finished. |

### Drag and drop

| Event | Raised when |
|---|---|
| `DragStart` | A drag begins on the element. |
| `DragEnter` | A drag enters the element. |
| `DragOver` | A drag moves over the element. |
| `DragLeave` | A drag leaves the element. |
| `Drop` | Something is dropped on the element. |
| `DragEnd` | The drag finished. |

### Media

A [`VideoView`](media.md#show-a-video) raises these events.

| Event | Raised when |
|---|---|
| `Loaded` | The size and duration are known. |
| `Play` | Playback starts. |
| `Pause` | Playback pauses. |
| `TimeUpdate` | The position changes during playback. |
| `Ended` | Playback reaches the end. |
| `Error` | The media can't be played. |

### Application and system

| Event | Raised when |
|---|---|
| `Error` | An uncaught error occurred in a callback. See [Handle errors](#handle-errors-at-the-application-boundary). |
| `NativeMessage` | The operating system sent a message that Topaz does not handle itself. The details hold `Message`, `Param1` to `Param3` and `Result`. |

Not every element raises every event. A component raises the events that make sense for it.

## The event details

A handler receives the sender and a map of details. Read only the keys that matter for the event.

| Key | Meaning |
|---|---|
| `Type` | The event name. The interpreter reports it in lowercase, for example `click`. |
| `X`, `Y` | Pointer position relative to the element. |
| `ScreenX`, `ScreenY` | Pointer position on the screen. |
| `Buttons` | Mouse buttons as a bit set. `1` primary, `2` secondary, `4` auxiliary, `8` and `16` the extra buttons. |
| `Clicks` | Click count for `MouseDown` and `Click`. |
| `DeltaX`, `DeltaY` | Scroll distance for `Wheel`. |
| `Ctrl`, `Shift`, `Alt`, `Meta` | Modifier keys held during the event. |
| `Key` | Key code for `KeyDown` and `KeyUp`. |
| `Text` | Text for `Char`, or the message for `Error`. |
| `Width`, `Height` | New size for `Resizing` and `Resized`. |

## Touch and gestures

A touch screen drives the mouse events through the operating system, so `Click` and `MouseDown` already work with a finger. Use `Touch` and `Gesture` when you need several fingers or gestures such as pinch and rotate. They are available on Windows.

A window reports one kind of touch input at a time. Choose it with the `TouchMode` property of the [window](window.md):

| `TouchMode` | The window raises | Use it for |
|---|---|---|
| `'Simple'` (default) | `Gesture` | Pan, zoom, rotate and double tap, with the system doing the recognition. |
| `'Advanced'` | `Touch` | Raw touch points, so that you can recognize your own gestures. |

```topaz
use Core.GUI(Window);

var Main := Window();
Main.TouchMode := 'Advanced';
Main.Events['Touch'] := ^@VarArgs function(): Boolean;
  var Details := VarArgs[1];
  PrintLine(Details['TouchCount'], ' finger(s)');
  Result := true;
end;
```

### Touch details

`Touch` adds `TouchCount` and `Touches` to the details. `Touches` is a map from the point number (`'0'`, `'1'`, and so on) to the details of one finger.

| Key | Meaning |
|---|---|
| `Phase` | `Begin`, `Update`, `End`, `Cancel` or `None`. |
| `ScreenX`, `ScreenY` | Position of the finger on the screen. |
| `RadiusX`, `RadiusY` | Size of the contact area, when the device reports it. |
| `Rotation` | Orientation of the contact. |
| `Force` | Pressure from `0` to `1`, when the device reports it. |

```topaz
use Core.GUI(Button);

var Surface := Button();
Surface.Events['Touch'] := ^@VarArgs function(): Boolean;
  var First := VarArgs[1]['Touches']['0'];
  PrintLine(First['Phase']);
  Result := true;
end;

Surface.Fire('Touch', 5, 6);
```

```text
Begin
```

`Fire('Touch', X, Y)` simulates one finger that touches down at the point. That is how you test a touch handler without a touch screen.

### Gesture details

`Gesture` adds these keys:

| Key | Meaning |
|---|---|
| `Gesture` | `Start`, `End`, `Zoom`, `Pan`, `Rotate`, `DoubleTap`, `PressAndTap` or `None`. |
| `Scale` | Zoom factor for `Zoom`. |
| `Rotation` | Rotation in degrees for `Rotate`. |
| `X`, `Y`, `ScreenX`, `ScreenY` | Where the gesture happened. |

!!! note "Tested without hardware"
    The simulated touch above and the property are covered by tests. Real touch input has not been tried on a physical touch screen in this documentation, and macOS and Linux do not raise `Touch` or `Gesture` yet.

## Choose an event

| Event | Typical source | State to read |
|---|---|---|
| `Click` | `Button` or another activatable control | Read the control's properties when the action depends on current form state. |
| `Change` | Editable or numeric control, such as `SpinEdit` | Read `Text` or `Value` from the control rather than guessing which part of the payload contains the new value. |
| `Select` | `ComboBox`, `ListBox`, `ListView`, or `TreeView` | Read `SelectedIndex`. Keep model IDs separately when a control supports them. |
| `Resized` | `Window` or visual control | Update dependent layout only when needed. Unconditionally resizing the same control in its handler can cause repeated events. |
| `DpiChanged` | `Window` (Windows only) | Read the updated `PPI` if you manage scale-dependent assets. |
| `DrawItem` | Owner-drawn `ComboBox` | Draw using the supplied canvas during the callback. |

`Events['Name']` reads whether a handler is registered. Assigning a handler replaces the previous handler for that name. Use `Events.Remove('Name')` to unregister it. `Fire(Name[, X, Y]): Boolean` on an element dispatches a named event directly. It is useful for testing a handler, but it does not simulate the operating system's complete input sequence.

## Handle errors at the application boundary

Use `try` and `except` inside a callback for expected failures and `finally` for cleanup. An uncaught GUI callback error can reach `Application.Events['Error']`. Its details map is `VarArgs[1]` and includes `Type`, `Source`, and `Message`. Return `true` from this handler to mark the error handled or `false` to keep normal error reporting. That return convention is specific to the error handler and should not be assumed for unrelated events.
