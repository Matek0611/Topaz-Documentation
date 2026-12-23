---
description: Labels, buttons, inputs, lists and other native desktop controls.
tags:
    - Standard Library
    - Core Library
    - GUI
---

# System Native Components

Import built-in desktop controls directly from `Core.GUI`. A control is available under the same Topaz name across supported backends, but its appearance and interaction may follow the host desktop.

| Use case | Built-in components |
|---|---|
| Display or edit text | `TextLabel`, `TextBox` |
| Trigger an action or choose a state | `Button`, `CheckBox`, `RadioButton`, `ToggleSwitch` |
| Display lists and hierarchies | `ComboBox`, `ListBox`, `ListView`, `TreeView` |
| Group or scroll content | `Panel`, `GroupBox`, `ScrollView`, `TabControl` |
| Present progress or choose a numeric value | `ProgressBar`, `Slider`, `SpinEdit` |
| Render custom content | `CustomControl`, `Canvas`, `Graphic` |
| Keep commands accessible from the desktop tray or menu bar | [`TrayIcon`](tray-icons.md) |

Use built-in controls when their existing behavior matches your needs. Bundled `Crystal` modules provide additional UI building blocks. They are separate package imports, such as `Crystal.Ribbon`, and require the package to be available to the interpreter.

## Choose a control by interaction

| Component | Appropriate use | State or behavior |
|---|---|---|
| `TextLabel` | Display status, a caption, or instructions | Assign `Text` when the displayed value changes. |
| `Button` | Request a one-time action | Set its `Text` caption and attach a `Click` handler through `Events`. |
| `CheckBox` | Let the user enable or disable an option | Use `Checked` for the Boolean state rather than reading the caption. |
| `Panel` | Lay out related controls | Attach visual children with `AddChild`. Use `Update` to set layout properties together. |
| `ScrollView` | Make oversized content reachable | Attach content to the scroll container and [configure its scrollbars](components.md#scrollbars) there. |

Use the [desktop counter tutorial](../../../get-started.md#6-build-a-desktop-counter) to see a button update a label. For event callback syntax and a programmatic click example, see [GUI Events](events.md).

## Text and choice controls

| Component | Members and behavior |
|---|---|
| `TextLabel` | Assign `Text` to display a caption or a status. Use `Update` with `FontSize` for headings. |
| `TextBox` | Read or set `Text`. Set `Placeholder` for an empty-field hint, `Multiline` for a text area, or `Password` to mask displayed characters. Masking does not turn the value into secure storage. |
| `Button` | Set `Text` and handle `Click`, or assign an `Action` for a command shared with other controls. `Source: Graphic` supplies an optional image. |
| `CheckBox`, `ToggleSwitch` | Use `Checked: Boolean` for an independent on/off value. Set `Enabled` through `Update` to disable interaction without hiding the control. |
| `RadioButton` | Give related controls the same `Group` setting and read `Checked` to determine the selected choice. Use a distinct group name for an independent set. |
| `ComboBox`, `ListBox` | Add one choice with `AddItem(Text)`, or replace choices with the `Items` map setting using `|` between items. `SelectedIndex` is zero-based. Use `select` to respond to a selection. |
| `Slider`, `ProgressBar`, `SpinEdit` | Set `Min`, `Max`, and `Value` together through `Update`. A slider or spin edit accepts input, whereas a progress bar displays a value supplied by the program. `SpinEdit.Step` sets its increment. |
| `Image` | Assign `Source: Graphic` to display a loaded image. Set the control's layout size separately from the image's pixel dimensions. |

### Example: a form with common controls

```topaz
use Core.GUI(Window, Panel, TextLabel, TextBox, CheckBox, ComboBox, Slider,
  ProgressBar, Button, Application as App);

var MainWindow := Window();
MainWindow.Title := 'Trip form';

var Form := Panel();
Form.Update(#['Display': 'flex', 'FlexDirection': 'column',
  'Padding': 12, 'Gap': 8, 'Width': '100%', 'Height': '100%']);

var Heading := TextLabel();
Heading.Text := 'Plan a trip';
Heading.Update(#['FontSize': 18]);

var Name := TextBox();
Name.Text := 'Zofia Wiśniewska';

var City := ComboBox();
City.AddItem('Siedlce');
City.AddItem('Warszawa');
City.AddItem('Łuków');
City.SelectedIndex := 1;

var Insurance := CheckBox();
Insurance.Text := 'Add travel insurance';
Insurance.Checked := true;

var Budget := Slider();
Budget.Update(#['Min': 0, 'Max': 100, 'Value': 60]);

var Progress := ProgressBar();
Progress.Update(#['Min': 0, 'Max': 100, 'Value': 40]);

var Submit := Button();
Submit.Text := 'Save trip';

Form.AddChild(Heading);
Form.AddChild(Name);
Form.AddChild(City);
Form.AddChild(Insurance);
Form.AddChild(Budget);
Form.AddChild(Progress);
Form.AddChild(Submit);
MainWindow.AddElement(Form);
MainWindow.Resize(420, 300);
MainWindow.Show();
App.Run();
```

The window shows a heading, a text box, a combo box with **Warszawa** selected, a checked check box, a slider at 60, a progress bar at 40, and a **Save trip** button. Appearance follows the host desktop theme.

![A "Trip form" window with a heading, text box, combo box, check box, slider, progress bar and Save trip button](../../../assets/images/examples/gui-form.png){ .screenshot loading=lazy width=420 }


## List and tree models

`ListView` and `TreeView` return IDs when adding model objects. Use those IDs for mutation. `SelectedIndex` is an index, not an ID. Do not pass it directly to `SetCell`, `SetNode`, or `Remove`.

| Component | Member | Behavior |
|---|---|---|
| `ListView` | `AddColumn(Text, Width): Integer` | Defines a column and returns its ID. |
| `ListView` | `AddGroup(Text): Integer`, `SetGroup(Id, Text)` | Creates or renames a row group. |
| `ListView` | `AddRow(Cells, GroupId): Integer` | Adds a row from an array of strings and returns its ID. Supply one cell per column. Pass `0` for an ungrouped row. |
| `ListView` | `SetCell(RowId, ColumnId, Text)` | Edits a cell by its row and column IDs. |
| `ListView` | `Columns`, `Groups`, `Rows` | Read model data as maps. Use the mutation methods to update the control. |
| `TreeView` | `AddNode(ParentId, Text): Integer` | Adds a node under the given parent. Pass `0` for a root node. |
| `TreeView` | `SetNode(Id, Text, Expanded)` | Changes the node's caption and its expansion state. |
| `TreeView` | `Nodes` | Reads the node map. Removing a parent with `Remove('node', Id)` also removes its descendants. |
| Both | `SetGraphicList(Graphics)`, `SetImage(Id, Image)`, `GetImage(Id)` | Provide an image list or associate an individual graphic with a row or node. |
| Both | `Remove(Collection, Id)`, `Clear()` | Remove one model object or clear the control's model. For `ListView`, the collection identifies a `row`, `column`, or `group`. |

### Example: edit a row by ID

```topaz
use Core.GUI(ListView);

var Contacts := ListView();
Contacts.AddColumn('Name', 160);
var CityColumn := Contacts.AddColumn('City', 120);
var Cells: array of String := ['Zofia Wiśniewska', 'Lublin'];
var ContactId := Contacts.AddRow(Cells, 0);
Contacts.SetCell(ContactId, CityColumn, 'Siedlce');
```

Attach `Contacts` to a window to display the row. Its second cell shows **Siedlce**. Keep the ID returned by `AddRow()` if a later command will edit that contact.

![A ListView in a "Contacts" window with Name and City columns and one row: Zofia Wiśniewska, Siedlce](../../../assets/images/examples/gui-listview.png){ .screenshot loading=lazy width=360 }


## Status and command bars

`StatusBar.AddPanel(Text, Width)` returns the panel ID. Pass it to `SetPanel(Id, Text)` when the status changes, or to `Remove('panel', Id)` to remove the panel. `Clear()` removes all panels.

`ToolBar.AddAction(Action)` adds a command and `AddSeparator()` separates groups. Use [Actions and Menus](actions-and-menus.md) to share command state rather than copying the same handler into each button.

