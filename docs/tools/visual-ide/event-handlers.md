---
icon: material/lightning-bolt-outline
description: Connect the controls of a designed window to methods with the Handles attribute.
tags:
    - Tools
    - GUI
---

# Event handlers

An event handler is a public method of the form that runs when something happens to a control. The `@Handles` attribute names the control and the event.

![The code view of a window with a form component and a method marked with the Handles attribute](../../assets/images/examples/tvide-form-code.png){ .screenshot loading=lazy }

## Add a handler

1. Select a control in the [window designer](window-designer.md).
2. On the **Window design** page of the ribbon, select **Add handler**.

The IDE connects the default event of the control to an empty method. To choose another event, select **Events** in the toolbar of the **Properties** panel.

## Structure of a form

A new window comes with this program. `MainFormDesign` is the generated module, and each control is a public field of `View`.

```topaz title="MainForm.tpz"
use module MainFormDesign(*);
use Crystal.Design(EventArgs);
use Crystal.Forms(Handles, BindHandlers);
use Core.Text(Trim);

type of
  MainForm = component
    public var View: MainFormView;

    constructor();
      Self.View := MainFormView();
      BindHandlers(Self, Self.View);
    end;

    @Handles('AddButton')
    public method AddButtonClick(E: EventArgs);
      var Name := Trim(Self.View.NameBox.Text);
      if Name = '' then exit;
      Self.View.ContactList.Add(Name);
      Self.View.NameBox.Text := '';
    end;
  end;
end;

var Form := MainForm();
Form.View.Run();
```

`BindHandlers` finds the methods marked with `@Handles` and connects them. Without that call, no handler runs.

## Choose the control and the event

| Attribute | Runs the method when |
|---|---|
| `@Handles('AddButton')` | `AddButton` raises `OnClick`, the default event. |
| `@Handles('NameBox', EventName := 'OnChange')` | `NameBox` raises `OnChange`. |
| `@Handles('', EventName := 'OnShow')` | The window raises `OnShow`. |

An empty name stands for the window with its menus, actions and dialogs. Repeat the attribute to use one method for several events.

## Rules

- A handler must be public and take one `EventArgs` parameter.
- An event of a control has one handler.
- The designer adds and removes the `@Handles` lines of the bindings made in it. It keeps the lines you write yourself.
- A program that connects events with `Handle('Name', Name)` calls from an earlier version keeps working in that form.

## See also

- [Crystal forms](../../standard-library/preinstalled-packages/crystal/forms.md)
