---
description: Crystal buttons, boxes and sliders for forms.
tags:
    - Standard Library
    - GUI
---

# Crystal Form Controls

Import form components from `Crystal.Buttons`, `Crystal.Boxes`, or `Crystal.Sliders`. These components supply their own presentation and expose typed properties. For example, `CrystalLabel.Caption` is not the same member as the native `TextLabel.Text`. See [shared features](design.md) for sizing, naming, and events that are common to multiple components.

## Labels and text input

| Component | Member | Behavior |
|---|---|---|
| `CrystalLabel` | `Caption: String` | Text drawn by the label. Use `Name` for a design-time identifier instead. |
| `CrystalLabel` | `FontSize: Double`, `Bold: Boolean` | Set the size and weight without changing the caption. |
| `CrystalLabel` | `Align`, `Tone`, `Theme` | Set label alignment and appearance. Use the same theme as related controls for a consistent look. |
| `CrystalTextBox` | `Text: String`, `Placeholder: String` | `Text` is the current editor value. The placeholder is a hint, not a starting value. |
| `CrystalTextBox` | `Multiline`, `Password: Boolean` | Allow several lines or mask the displayed characters. Reading `Text` still returns the entered text. |
| `CrystalTextBox` | `OnChange` | Runs on input. Read the updated `Text` from the textbox. Assigning `Text` is not a request to simulate user input. |

## Buttons and Boolean choices

[`CrystalButton`](index.md#crystalbutton-component) runs a command. Set `Toggle` if the command also changes its own `Checked` state.

`CrystalCheckBox()` is a separate choice control. Set `Caption` for the label, `Checked` for the value, and `Enabled` to control activation. Set `Radio` to make activation set `Checked` to `true` rather than toggle it. This component does not assign radio groups or clear other checkboxes for you. Use `OnChange` to observe activation. Calling `Activate()` does nothing when disabled. Setting `Checked` directly changes the state without invoking `OnChange`.

## Lists and dropdowns

### `CrystalListBox`

| Member | Behavior |
|---|---|
| `Items: array of String`, `ItemsText: String` | Replace all choices with an array or with one label per line. |
| `Add(Text)`, `Clear()` | Append a choice or remove all choices. |
| `SelectedIndex: Integer`, `Select(Index)` | Read or set the current zero-based selection. `-1` clears it. An index above the end is clamped to the last item. A changed selection invokes `OnChange`, including when changed from code. |
| `SelectedText(): String` | Returns the selected label or an empty string when no item is selected. Use `SelectedIndex` if an empty label is itself a valid item. |
| `ItemHeight`, `HorizontalScroll` | Control row height and whether long labels can be reached by scrolling horizontally. |

### `CrystalComboBox`

Set `Items` or `ItemsText` for available options and read `Text` for the current value. Set `Editable` to allow a value that does not appear in the options. Use `OnChange` to respond to a user change. Do not copy native `ComboBox.SelectedIndex` code into this component. Its public value is text.

### Example: read and clear a city selection

```topaz
use Crystal.Boxes(CrystalListBox);

var Cities := CrystalListBox();
Cities.Items := ['Siedlce', 'Warszawa', 'Łuków'];
Cities.OnChange := ^function();
  PrintLine(Cities.SelectedIndex, ': ', Cities.SelectedText());
end;
Cities.Select(1);
Cities.Select(-1);
```

The callback runs twice. The first line is `1: Warszawa`. The second starts with `-1:` and has no city name. No window is needed to exercise this selection logic.

![A "Cities" window with a CrystalListBox listing Siedlce, Warszawa and Łuków, with Warszawa selected](../../../assets/images/examples/crystal-listbox.png){ .screenshot loading=lazy width=360 }


## `CrystalSlider`

| Member | Behavior |
|---|---|
| `Minimum`, `Maximum: Double` | Define the value range. Configure a minimum no greater than the maximum before writing the value. |
| `Value: Double` | Current value. Assignment applies `Step` quantization when enabled and clamps to the range. Programmatic assignment does not invoke `OnChange`. |
| `Step: Double` | Quantization increment relative to `Minimum` when positive. A nonpositive step leaves values unquantized. |
| `Vertical`, `ShowTicks`, `TickFrequency`, `ShowValueTip` | Control orientation, scale marks, and the value tip independently of the stored value. |
| `OnChange` | Argument-free notification for an interaction that changes the value. Read `Value` in the callback. |

## `Pages` and `Container`

`Pages.AddPage(Title): Panel` creates a tab and returns its content panel. Attach controls to that panel. The first page becomes selected automatically. `PageIndex` and `SetPageIndex(Index)` use zero-based indexes. They ignore invalid indexes and an assignment to the already active page. A changed page calls `OnChange`.

`Container` groups controls with a caption and optional border or background. Use `Layout`, `Padding`, `Gap`, and `Columns` to configure the layout. Call `AddControl(Control)` or `RemoveControl(Control)` to keep the visual layout and the `Controls` collection in sync. See the [`LayoutHost` feature](design.md#layouthost-feature) for the distinction between tracked children and raw visual elements.
