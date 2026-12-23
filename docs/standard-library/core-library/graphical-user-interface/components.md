---
description: Lay out controls in panels and scroll views.
tags:
    - Standard Library
    - Core Library
    - GUI
---

# GUI and No-GUI Components

Use a `Panel` or `ScrollView` as a container. Add a child with `AddChild` after constructing it. Controls such as `Button`, `TextLabel`, and `TextBox` are visible, while objects such as `Action` and `ActionList` describe behavior and are not visual children.

```topaz
use Core.GUI(Window, Panel, TextLabel, Application as App);

var MainWindow := Window();
MainWindow.Title := 'Component layout';

var Content := Panel();
Content.Update(#['Display': 'flex', 'FlexDirection': 'column',
  'Padding': 12, 'Width': '100%', 'Height': '100%']);

var Status := TextLabel();
Status.Text := 'Ready';
Content.AddChild(Status);
MainWindow.AddElement(Content);

MainWindow.Show();
App.Run();
```

The window displays a **Ready** label in a panel with padding. Use direct properties for individual changes and `Update` with a property map to configure related settings together. Attach children to the container responsible for their layout rather than relying on construction order to make them appear.

![A window titled "Component layout" with a padded "Ready" label](../../../assets/images/examples/gui-component-layout.png){ .screenshot loading=lazy width=360 }


## Shared members

| Member | Behavior |
|---|---|
| `Name: String` | Identifies a control in code. It does not change the visible caption. |
| `Update(Properties)` | Applies a map of property names to values, for example `#['Enabled': false, 'Visible': true]`. Use properties supported by the control receiving the map. |
| `Retrieve(Name): auto` | Reads a named property when the control has no direct accessor for it. For example, `Retrieve('Enabled')` reads the enabled state. |
| `AddChild(Child)`, `RemoveChild(Child)` | Attach or detach a visual child. Put these calls on its container. Detaching is not the same operation as `Dispose()`. |
| `Focus()` | Requests keyboard focus. A hidden or non-focusable control is not a suitable target. |
| `Invalidate()`, `InvalidateArea(X, Y, W, H)` | Request repainting after a custom visual changes. Prefer invalidating a region when only that region changed. |

## Lay out children

The parent decides how to arrange its **direct** children. Set the layout mode on the parent with `Update`, and set each child's size, flex options, or grid placement on that child. Nest containers when different parts of the interface need different layouts: for example, put a flex toolbar and a grid form inside a vertical flex panel.

| `Display` | Arrangement | Use it for |
|---|---|---|
| `'block'` (default for `Panel` and `ScrollView`) | Stacks children vertically in the order you add them. Containers and labels with automatic widths normally stretch. Some controls, such as buttons, use their measured width instead. | Lists of content or a simple vertical stack. |
| `'flex'` | Arranges children along one axis and can distribute spare space, shrink children, or wrap them onto new lines. | Toolbars, button rows, and layouts with a fixed header or sidebar. |
| `'grid'` | Arranges children in rows and columns with shared track sizes. | Forms with aligned labels and fields. |
| `'none'` | Removes the element from layout so its siblings do not reserve space for it. | Sections that should collapse while hidden. |

### Size and spacing

| Setting | How it affects layout |
|---|---|
| `Width`, `Height` | Use a number such as `160` (or a string such as `'160px'`) for a fixed logical size. Use `'auto'` to let the layout and the control's measured size decide. A percentage such as `'50%'` needs a known available size on that axis. Setting a child's height to `'100%'` does not give an auto-height parent a definite height. |
| `MinWidth`, `MinHeight`, `MaxWidth`, `MaxHeight` | Constrain the size a layout assigns. A large minimum can cause overflow even if the child is allowed to shrink. |
| `Padding`, `Margin` | Padding is inside the element, around its content. Margin is outside the element. Use `12` for all sides, `'8 16'` for vertical and horizontal, or `'8 16 12 4'` for top, right, bottom, and left. Use plain numbers in these strings. |
| `BorderBox` | Defaults to `true`: a specified width or height includes padding and border, but not margin. Set it to `false` to specify the content size instead. |
| `Gap`, `RowGap`, `ColumnGap` | Space between children or tracks in flex or grid. `Gap` sets both axes. Use padding for space between the outermost children and the container edge. |

These are [logical sizes](window.md#display-scaling-dpi). Do not scale them manually for a high-DPI monitor.

### Flex: distribute space along one axis

`FlexDirection` sets the main axis: `'row'` (default) runs horizontally, and `'column'` runs vertically. The `'-reverse'` variants reverse the direction. `JustifyContent` positions the group along the main axis (`'start'`, `'end'`, `'center'`, `'space-between'`, `'space-around'`, or `'space-evenly'`). `AlignItems` controls the perpendicular axis (`'start'`, `'end'`, `'center'`, or `'stretch'`, the default). Set `AlignSelf` on one child to override that alignment.

| Child setting | What it does |
|---|---|
| `FlexBasis` | Starting size on the main axis. With `'auto'` (default), the layout uses the child's `Width` in a row or `Height` in a column, if specified, and otherwise measures it. |
| `FlexGrow` | Share of the positive space left on that line. A child with `1` takes all the spare space if it is the only one that grows. The default is `0`. |
| `FlexShrink` | Lets the child give up space when its line is too small. The default is `1`. Use `0` to keep a fixed-size header or sidebar from shrinking. |

Set `FlexWrap` to `'wrap'` to allow a new line when children no longer fit on the current line. The default is `'nowrap'`. For a resizable window with a fixed header, see the [flex and scroll example](window.md#lay-out-the-window-contents).

### Grid: align controls in rows and columns

Set `GridColumns` to a space-separated track list such as `'120 1fr'`. The first column is 120 logical units wide, and the second gets the width left after the fixed column and gap. For two flexible columns, `'1fr 2fr'` divides that remaining space in a 1:2 ratio. Columns also accept percentages and `'auto'`. An auto column measures its non-spanning children.

Rows size to their content by default. Set `GridRows` for explicit heights, for example `'32 auto'`. Percentage row heights need a grid with a known height. The `fr` unit distributes **column** width, not row height.

By default, children fill cells across each row in insertion order. For an exact cell, set **both** `GridRow` and `GridColumn` on the child, starting at **1**. Use `ColumnSpan` or `RowSpan` to cover more than one cell. Explicit positions can overlap, so assign distinct cells unless you intend to stack elements.

```topaz
use Core.GUI(Panel, TextLabel, TextBox);

var Form := Panel();
Form.Update(#['Display': 'grid', 'GridColumns': '120 1fr',
  'ColumnGap': 10, 'RowGap': 6, 'AlignItems': 'center']);

var NameLabel := TextLabel();
NameLabel.Text := 'Name';
var NameField := TextBox();
var EmailLabel := TextLabel();
EmailLabel.Text := 'Email';
var EmailField := TextBox();

Form.AddChild(NameLabel);
Form.AddChild(NameField);
Form.AddChild(EmailLabel);
Form.AddChild(EmailField);
```

Attach `Form` to a window or another container. When the available width changes, the fields resize together while the labels stay in the fixed-width column.

### Positioning, overflow, and tabs

- Use `Position: 'relative'` to offset an element without moving its siblings. Use `'absolute'` for an overlay that should not consume a slot in block, flex, or grid layout. Set `Left`, `Top`, `Right`, or `Bottom` in fixed logical units. Percentage offsets are not supported. Use ordinary layout for controls that should move as the window resizes rather than placing each one at fixed coordinates.
- Use `Overflow: 'hidden'` to clip content, or use a [`ScrollView`](#scrollbars) when users need to reach it. A scroll view needs a viewport smaller than its content on at least one axis. Do not set both the viewport and its content to the same fixed height if the content should scroll.
- For tabs, give each page its own container and call `TabControl.AddTab(Title, Page)`. The page's container lays out its children. `SelectedIndex` is zero-based, and `RemoveTab(Page)` takes the page object, not its index.

Use the [built-in controls reference](system-components.md) for properties specific to an individual widget.

### Layout examples

Each example below changes only how `Content`, a `Panel`, arranges its children. The window setup is the same as in the first example on this page: add `Content` to the window with `AddElement`, show the window, and run the application. Screenshots come from those programs running.

#### Block

With the default `'block'` display, children stack vertically in the order you add them. Labels take their natural height. The button keeps its measured width instead of stretching.

```topaz
Content.Update(#['Padding': 12, 'Width': '100%', 'Height': '100%']);
```

![A window with two labels, a button that keeps its own width, and a last label stacked vertically](../../../assets/images/examples/layout-block.png){ .screenshot loading=lazy width=440 }

#### Flex row

`'flex'` with `FlexDirection` set to `'row'` places children side by side. `Gap` adds space between them, and `FlexGrow` on one child gives it the remaining width. The two buttons without `FlexGrow` keep their measured width.

```topaz
Content.Update(#['Display': 'flex', 'FlexDirection': 'row',
  'Padding': 12, 'Gap': 8, 'Width': '100%', 'Height': '100%']);
Middle.Update(#['FlexGrow': 1]);
```

![A row of three buttons: a narrow Fixed button, a wide Grows button filling the spare width, and another narrow Fixed button](../../../assets/images/examples/layout-flexrow.png){ .screenshot loading=lazy width=440 }

By default the children also stretch to the height of the row. In the screenshot, each button is as tall as the panel.

#### Flex column

With `FlexDirection` set to `'column'`, children stack vertically and stretch to the container width. This suits a simple form.

```topaz
Content.Update(#['Display': 'flex', 'FlexDirection': 'column',
  'Padding': 12, 'Gap': 8, 'Width': '100%', 'Height': '100%']);
```

![A column with a Title label, a full-width text box and a full-width Save button](../../../assets/images/examples/layout-flexcol.png){ .screenshot loading=lazy width=440 }

#### Grid

`'grid'` arranges children in rows and columns. `GridColumns` defines the tracks: `'100 1fr'` gives the first column a fixed width of 100 and the second the remaining space. Children fill the cells in the order you add them, so add each label and its field as a pair.

```topaz
Content.Update(#['Display': 'grid', 'GridColumns': '100 1fr',
  'Padding': 12, 'Gap': 8, 'Width': '100%', 'Height': '100%']);
```

![A form with a Name, City and Phone label in a fixed-width left column and a text box for each in the wide right column](../../../assets/images/examples/layout-grid.png){ .screenshot loading=lazy width=440 }

#### Hidden children

A child with `Display` set to `'none'` is removed from layout, so its siblings do not reserve space for it. Here the second label is hidden and the third moves up with only the normal `Gap` after the first.

```topaz
Content.Update(#['Display': 'flex', 'FlexDirection': 'column',
  'Padding': 12, 'Gap': 8, 'Width': '100%', 'Height': '100%']);
Hidden.Update(#['Display': 'none']);
```

![A window showing two labels one under the other, with no empty space where the hidden label would be](../../../assets/images/examples/layout-none.png){ .screenshot loading=lazy width=440 }

#### Nested containers

Use a different layout for each part of the interface by nesting panels. A horizontal flex toolbar and a grid form sit inside a vertical flex panel.

```topaz
var Bar := Panel();
Bar.Update(#['Display': 'flex', 'FlexDirection': 'row', 'Gap': 8]);

var Form := Panel();
Form.Update(#['Display': 'grid', 'GridColumns': '80 1fr', 'Gap': 8]);

Content.Update(#['Display': 'flex', 'FlexDirection': 'column',
  'Padding': 12, 'Gap': 8, 'Width': '100%', 'Height': '100%']);
Content.AddChild(Bar);
Content.AddChild(Form);
```

![A window with an Open and Save button row above a two-column form with Name and City fields](../../../assets/images/examples/layout-nested.png){ .screenshot loading=lazy width=440 }

## Scrollbars

A `ScrollView` shows a scrollbar on each axis where its content exceeds the viewport. Set `Width` and `Height` on the `ScrollView` to constrain the viewport, and add the content as children. Apply scrollbar settings to the `ScrollView` itself, not to the children or the `Window`.

### How scrollbars behave

Scrollbars follow the WinUI 3 interaction model, so they are not drawn permanently:

- **At rest** the scrollbar is hidden. An idle `ScrollView` looks like plain content.
- **On scroll or pointer movement** it fades in as a thin indicator, and stays visible for about one second after the last activity before fading out.
- **Under the pointer** it expands to its full thickness. Dragging the thumb keeps it expanded and visible until you release it.
- **From code**, setting `ScrollY` or `ScrollX` moves the content but does not reveal the bar. Only user interaction does.

`ScrollbarWidth` sets the full, expanded thickness: `'auto'` is 12 pixels, `'thin'` is 6, `'none'` hides the bars, and a number is used as pixels. Because the bar auto-hides, a screenshot taken without scrolling or hovering shows no scrollbar even when the content overflows.

The screenshots below were taken with the pointer over the scrollbar, so the bar is revealed and expanded. Each shows 20 rows in a 140-pixel-high viewport, with only six rows visible at a time.

![A window whose ScrollView shows the default expanded scrollbar with a gray thumb, arrow buttons and a light track](../../../assets/images/examples/scrollbar-default.png){ .screenshot loading=lazy width=357 }

| Key for `Update` or `Retrieve` | Accepted values for `Update` |
|---|---|
| `ScrollBars` | `true` (default) shows scrollbars where needed. `false` hides both. |
| `ScrollbarWidth` | `'auto'` (default), `'thin'`, `'none'`, or a non-negative pixel size such as `12` or `'12px'`. Sets the thickness of both bars. Percentages are not accepted. |
| `ScrollbarColor` | `'auto'` (default) or exactly two unsigned 32-bit RGBA colors in `[thumb, track]` order. The thumb is the draggable part, and the track is the area it moves in. Use `$RRGGBBAA` literals, with alpha last. CSS color strings are not accepted. Pass the pair as an `array of Natural`. A plain array literal is typed as signed and is rejected. |

This example puts 20 labels in a 140-pixel-high viewport, so the remaining labels are reachable by scrolling. Move the pointer over the view or use the mouse wheel to reveal the bar, then drag the blue thumb to move through the list.

```topaz
use Core.GUI(Window, ScrollView, TextLabel, Application as App);

var MainWindow := Window();
MainWindow.Title := 'Custom scrollbars';
MainWindow.Resize(360, 240);

var BarColors: array of Natural := [$3070D0FF, $E8EDF4FF];

var View := ScrollView();
View.Update(#['Width': 280, 'Height': 140, 'Padding': 8,
  'ScrollbarWidth': 12, 'ScrollbarColor': BarColors]);

for var I := 1..20 do begin
  var Row := TextLabel();
  Row.Text := 'Row ' + String(I);
  Row.Update(#['Height': 24]);
  View.AddChild(Row);
end;

MainWindow.AddElement(View);
MainWindow.Show();
App.Run();
```

![The same ScrollView with a 12-pixel scrollbar using a blue thumb and a pale blue track](../../../assets/images/examples/scrollbar-custom.png){ .screenshot loading=lazy width=357 }

Call `View.Update(...)` again to change the settings at runtime. Use `View.Update(#['ScrollbarWidth': 'none'])` to hide the bars without disabling scrolling. To restore the defaults, use `View.Update(#['ScrollBars': true, 'ScrollbarWidth': 'auto', 'ScrollbarColor': 'auto'])`.

### Wider scrollbars

Pass a pixel size to `ScrollbarWidth` for a bar thicker than the default, for example to make the thumb an easier target on a touch screen. The number is the thickness of the expanded bar.

```topaz
View.Update(#['ScrollbarWidth': 24]);
```

![A ScrollView with a 24-pixel scrollbar, noticeably wider than the default, with a large gray thumb and arrow buttons](../../../assets/images/examples/scrollbar-wide.png){ .screenshot loading=lazy width=357 }

### Thin and hidden scrollbars

Set `ScrollbarWidth` to `'thin'` for a narrower bar, for example in a dense list.

```topaz
View.Update(#['ScrollbarWidth': 'thin']);
```

![A ScrollView with the thin scrollbar setting, revealed while the pointer is over it](../../../assets/images/examples/scrollbar-thin.png){ .screenshot loading=lazy width=357 }

Set it to `'none'` to remove the bars while keeping the mouse wheel and touch scrolling. With the pointer over the same area, no bar appears.

```topaz
View.Update(#['ScrollbarWidth': 'none']);
```

![A ScrollView with scrollbars hidden: the content overflows but no bar is shown even with the pointer over it](../../../assets/images/examples/scrollbar-none.png){ .screenshot loading=lazy width=357 }
