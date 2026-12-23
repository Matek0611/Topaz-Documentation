---
description: Crystal.Design defines Topaz features that Crystal controls compose.
tags:
    - Standard Library
    - GUI
---

# Crystal.Design Features

`Crystal.Design` defines Topaz features that Crystal controls compose. These features are not controls and are not constructed separately. A component supplies the fields required by the feature, and users call the resulting members on that component. For an example, [`CrystalButton`](index.md#crystalbutton-component) composes `Designable`, `ElementProps`, and `EventSource` alongside its rendering behavior.

## `Designable` feature

Adds a control name, design-time placement state, and rules read by the form designer. The component supplies a backing `Root` control and the fields where placement and rules are stored.

### `Designable.Name: String`

Read-write property that forwards the control name to its backing `Root`. It identifies the control for design tooling. For a `CrystalButton`, use `Caption` instead to change the text shown to the user.

### `Designable.SetDesignRules(Dock: String, Singleton: Boolean, Movable: Boolean, Resizable: Boolean)`

Store constraints for the form designer. An empty `Dock` means free placement. The documented dock values are `top`, `bottom`, `left`, `right`, and `fill`. `Singleton` describes whether more than one instance is permitted in the design. `Movable` and `Resizable` specify what the designer should allow. This method stores rules rather than relaying out a running form.

Read the stored values with `RuleDock(): String`, `RuleSingleton(): Boolean`, `RuleMovable(): Boolean`, and `RuleResizable(): Boolean`.

## `ElementProps` feature

Exposes typed properties over the backing `Root` control. For example, writing `Opacity` invokes the feature's setter, which updates the backing control. Callers need not access `Root`.

### `ElementProps.Opacity: Double`

Read-write visibility fraction. Use `0` for transparent and `1` for opaque. This is separate from whether the control can be activated.

### `ElementProps.Margin: Double`

Read-write space around the control. Use padding on the container instead when you need space inside the container around all children.

### `ElementProps.Border: BorderSettings`

Read-only property returning a settings component for the control's border. The property itself cannot be replaced. Change the members of the returned settings component to update the border.

### `ElementProps.Action: String`

Read-write name of an action in a form action list. Setting this property is not the same operation as binding a specific action object with `BindAction`.

## `EventSource` feature

Shares callback wiring across controls. The composing component supplies the backing control and callback fields. The callbacks use `ControlEvent`, a function type with one [`EventArgs`](forms.md#eventargs) parameter. A function without parameters is accepted as well.

### `EventSource.BindAction(Action)`

Set `OnClick` to call the supplied action's `Execute()` method. Also copy `Enabled` and `Visible` into the backing control when binding. This is not a subscription to later changes in those properties.

### `EventSource.WireClick()` and `EventSource.WireEvents()`

Attach handlers to the backing control. `WireClick` installs the bridge from the backing control's `Click` event to `OnClick`. `WireEvents` installs bridges for other interactions such as double-click, mouse, keyboard, and focus events. These methods are for components that wire up their own backing controls. For an existing `CrystalButton`, assign its `OnClick` callback rather than replacing activation wiring.

## `ExtendedControl` feature

Adds the callbacks `OnMouseMove`, `OnChar`, `OnShow`, `OnHide` and `OnDragEnd`. A component that includes the feature calls `WireMoreEvents()` in its constructor.

## `AnnotatedControl` feature

Adds the `Tag` property, which stores any text your program wants to keep with a control, and the `OnResize` callback. A component that includes the feature calls `WireAnnotated()` in its constructor.

## `ThemedControl` feature

Adds the `Colors` settings, which replace colors of the theme for one control. A value of `0` follows the theme.

## `LayoutHost` feature

`LayoutHost` lets a Crystal container track its child components as well as attach their visual hosts. For example, a `Crystal.Boxes.Container` accepts `AddControl(Control)` and `RemoveControl(Control)`. Use these methods when the container needs to know which components belong to it. Adding directly to its underlying `Panel` does not register the component in the container's own collection.

## `@Inspectable` property metadata

Import `Inspectable` from `Crystal.Attributes` to describe a property for a Crystal inspector. The attribute describes how to present the property. It does not allocate storage or override the accessor's validation.

| Field | Role |
|---|---|
| `Category`, `Order` | Group and order entries in the property grid. |
| `DisplayName`, `Description` | Supply maps with a `default` entry and optional locale keys such as `en` or `pl`. |
| `Editor`, `Options` | Select an editor and provide its option data when needed. For example, use the `color` editor for a color property. |
| `ReadOnly` | Requests an entry that the inspector will not edit. Use a read-only accessor as well if ordinary code must be prevented from assigning the property. |
| `Kinds`, `Group` | Supply applicability and grouping metadata to the inspector. |

Use [`PropertyGrid.SetTarget()`](editors-and-views.md#propertygrid) to inspect a component. Changing its metadata changes the inspector presentation, not what the component stores.

## Example: use feature properties on a button

```topaz
use Crystal.Buttons(CrystalButton);

var Button := CrystalButton.New('Refresh');
Button.Name := 'refreshButton';
Button.Opacity := 0.5;
Button.Toggle := true;
Button.OnClick := ^function();
  PrintLine('activated');
end;

Button.Activate();
PrintLine(Button.Name);
PrintLine(Button.Opacity);
PrintLine(Button.Checked);
```

The output is `activated`, `refreshButton`, `0.5`, and `true`. `Name` and `Opacity` are properties supplied by features. `Toggle` and `Checked` belong to `CrystalButton` itself. The example exercises the members without opening a window. It does not test how opacity is rendered.

See [Feature properties](../../../language-reference/composition-oriented-programming/properties.md#feature-properties) for the language rules behind these members.
