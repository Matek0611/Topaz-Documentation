---
description: Connect the events of a Crystal form to its methods with Handles and BindHandlers, and read event details.
tags:
    - Standard Library
    - GUI
---

# Forms and event handlers

`Crystal.Forms` connects the events of controls to the methods of a form. You mark a method with `@Handles` and call `BindHandlers` once. The [Visual IDE](../../../tools/visual-ide/event-handlers.md) writes forms in this style, and you can use it in code you write by hand.

## Example

```topaz
use Crystal.Buttons(CrystalButton);
use Crystal.Design(EventArgs);
use Crystal.Forms(Handles, BindHandlers);

type CounterView = component
  public var AddButton, ResetButton: CrystalButton;

  constructor();
    Self.AddButton.Caption := 'Add';
    Self.ResetButton.Caption := 'Reset';
  end;
end;

type CounterForm = component
  public var View: CounterView;
  public var Total: Integer;

  constructor();
    Self.View := CounterView();
    BindHandlers(Self, Self.View);
  end;

  @Handles('AddButton')
  public method AddOne(E: EventArgs);
    Self.Total += 1;
  end;

  @Handles('ResetButton')
  public method Reset(E: EventArgs);
    Self.Total := 0;
  end;
end;

var Form := CounterForm();
Form.View.AddButton.Activate();
Form.View.AddButton.Activate();
PrintLine(Form.Total);
Form.View.ResetButton.Activate();
PrintLine(Form.Total);
```

```text
2
0
```

`Activate` does the same as a click, so the example runs without a window.

## `@Handles(Target[, EventName])`

Marks a public method as an event handler. Repeat the attribute to handle several events with one method.

| Field | Meaning |
|---|---|
| `Target` | The name of a public field of the view. An empty string means the view itself and the window in its `MainWindow` field. |
| `EventName` | The event to handle. The default is `'OnClick'`. |

The method takes one `EventArgs` parameter.

## `BindHandlers(Form, View)`

Connects every method of `Form` marked with `@Handles` to the controls of `View`. Call it after you create the view.

A Crystal event holds one handler. Binding replaces a function that you assigned earlier.

## `EventArgs`

Crystal events pass details in an `EventArgs` value from `Crystal.Design`. Each event fills in the fields that apply to it.

| Field | Type | Meaning |
|---|---|---|
| `Sender` | `auto` | The control that raised the event. |
| `Kind` | `String` | The name of the event. |
| `X`, `Y` | `Integer` | Pointer position in the control. |
| `ScreenX`, `ScreenY` | `Integer` | Pointer position on the screen. |
| `Buttons`, `Clicks` | `Integer` | Mouse buttons and number of clicks. |
| `DeltaX`, `DeltaY` | `Double` | Scroll distance. |
| `Key`, `Text` | `Integer`, `String` | The pressed key and the text it produced. |
| `Ctrl`, `Shift`, `Alt`, `Meta` | `Boolean` | Modifier keys. |
| `Width`, `Height` | `Integer` | New size in a resize event. |

When you assign a function to an event directly, the parameter is optional:

```topaz
use Crystal.Buttons(CrystalButton);
use Crystal.Design(EventArgs);

var Save := CrystalButton.New('Save');
Save.OnClick := ^function(E: EventArgs);
  PrintLine(E.Kind);
end;
Save.Activate();

Save.OnClick := ^function();
  PrintLine('saved');
end;
Save.Activate();
```

```text
click
saved
```

## See also

- [Event handlers in the Visual IDE](../../../tools/visual-ide/event-handlers.md)
- [Attributes](../../../language-reference/composition-oriented-programming/attributes.md)
- [GUI events](../../core-library/graphical-user-interface/events.md)
