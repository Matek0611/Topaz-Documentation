---
icon: material/application-edit-outline
description: Design a window visually in Topaz Visual IDE and learn which files the designer reads and writes.
tags:
    - Tools
    - GUI
---

# Window designer

The window designer builds a window from [Crystal](../../standard-library/preinstalled-packages/crystal/index.md) and native controls. It writes the code that creates the window, and you write the code that responds to it.

## Create a window

1. Press ++ctrl+shift+n++, or create a GUI project.
2. On the **Window design** page of the ribbon, select a component.
3. Select a place on the form.
4. Set the caption, size and other values in the **Properties** panel.
5. Press ++ctrl+s++ to save the window and generate its code.

Use the **Design** and **Code** buttons below the editor to switch between the form and its program.

## Components

| Ribbon group | Contains |
|---|---|
| Controls | Buttons, labels, text boxes and other Crystal controls. |
| Containers | Panels, pages and the ribbon, which hold other controls. |
| Data | Item view, grid and property grid. |
| Non-visual | Menus, action lists and dialogs. They appear in a tray and not on the form. |
| Native | Controls drawn by the operating system. |

Controls from an installed [component package](component-packages.md) are listed with the others.

## Arrange controls

Drag a control to move it and drag a handle to resize it. Select several controls to use the commands of **Edit** > **Window layout**, which align them, give them the same size, space them evenly and change their order. ++ctrl+d++ duplicates the selection.

## Properties and events

The **Properties** panel shows the selected control, or the window when nothing is selected. Its toolbar groups properties by category, sorts them by name, or shows events. See [Event handlers](event-handlers.md).

## Files

A window named `MainForm` consists of three files.

| File | Content | Edited by |
|---|---|---|
| `MainForm.tpzw` | The design: controls, properties and event bindings. | The designer |
| `MainFormDesign.tpz` | A module generated from the design. It declares `MainFormView`. | Nobody. It is replaced each time you save. |
| `MainForm.tpz` | The form and its event handlers. | You |

!!! warning
    Don't edit `MainFormDesign.tpz`. The next save discards your changes.

The `.tpzw` file is plain text, so it works well with version control:

```text title="MainForm.tpzw"
tvide-window 2

window
  Title = 'Contacts'
  Width = 444
  Height = 346

  control CrystalButton AddButton
    Caption = 'Add contact'
    Kind = 'accent'
    Left = 300
    Top = 46
    Width = 120
    Height = 32
    on OnClick = AddButtonClick
  end
end
```

## Limitations

- Custom containers and some non-visual components can't be designed yet.
- Generated code refers to an installed component by its absolute path on your computer.
- In the dark theme, some preview text is hard to read on a light form.
