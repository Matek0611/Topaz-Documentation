---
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
Trigger.Events['click'] := ^@VarArgs function(): Boolean;
  Count += 1;
  Result := true;
end;

Trigger.Fire('click');
PrintLine(Count);
```

The output is `1`. `@VarArgs` lets the callback receive arguments supplied by the event source. Do not assume that an application error event and a control click have the same arguments or use the return value in the same way.

## Choose an event

| Event | Typical source | State to read |
|---|---|---|
| `click` | `Button` or another activatable control | Read the control's properties when the action depends on current form state. |
| `change` | Editable or numeric control, such as `SpinEdit` | Read `Text` or `Value` from the control rather than guessing which part of the payload contains the new value. |
| `select` | `ComboBox`, `ListBox`, `ListView`, or `TreeView` | Read `SelectedIndex`. Keep model IDs separately when a control supports them. |
| `resized` | `Window` or visual control | Update dependent layout only when needed. Unconditionally resizing the same control in its handler can cause repeated events. |
| `dpichanged` | `Window` (Windows only) | Read the updated `PPI` if you manage scale-dependent assets. See [Display scaling (DPI)](window.md#display-scaling-dpi). |
| `drawitem` | Owner-drawn `ComboBox` | The event details map includes `Canvas`, `Index`, and `Selected`. Draw using the supplied canvas during the callback. |

`Events['name']` reads whether a handler is registered. Assigning a handler replaces the previous handler for that name. Use `Events.Remove('name')` to unregister it. `Fire(Name[, X, Y]): Boolean` on an element dispatches a named event directly. It is useful for testing a handler, but it does not simulate the operating system's complete input sequence.

## Handle errors at the application boundary

Use `try` and `except` inside a callback for expected failures and `finally` for cleanup. An uncaught GUI callback error can reach `Application.Events['error']`. Its details map is `VarArgs[1]` and includes `Type`, `Source`, and `Message`. Return `true` from this handler to mark the error handled or `false` to keep normal error reporting. That return convention is specific to the error handler and should not be assumed for unrelated events.
