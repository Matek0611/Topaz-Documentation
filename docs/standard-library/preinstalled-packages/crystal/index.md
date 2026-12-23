---
description: Higher-level desktop controls for Core.GUI applications.
icon: material/diamond-stone
tags:
    - Standard Library
    - GUI
---

# Crystal

Crystal adds higher-level desktop controls to [Core.GUI](../../core-library/graphical-user-interface/index.md). Use `Core.GUI` to create the application window and run its event loop. Use Crystal when you need controls such as a code editor, a property grid, or a docking layout.

## Component reference

| Need | Reference |
|---|---|
| Display and edit form values | [Form controls](form-controls.md) covers labels, text boxes, checkboxes, lists, dropdowns, sliders, and page containers. |
| Expose commands and status | [Toolbars, status bars, and ribbons](command-surfaces.md) covers the container and item APIs. |
| Edit documents, inspect data, or arrange a workspace | [Editors, data views, and docking](editors-and-views.md) covers both editor types, item and grid views, the property grid, and the docking model. |
| Show a context menu or a hint | [Context menus and hints](menus-and-hints.md) covers `CrystalContextMenu` and `RichHint`. |
| Ask for a file, color, font or answer | [Dialogs](dialogs.md) covers the dialog components. |
| Show pictures and video | [Pictures and video](media.md) covers `CrystalGraphicView`, `CrystalVideoView` and playback actions. |
| Connect events to methods | [Forms and event handlers](forms.md) covers `@Handles`, `BindHandlers` and `EventArgs`. |
| Share control settings and inspectable metadata | [Design features](design.md) covers feature members and the component root. |
| Draw the title bar yourself | [Title bar](title-bar.md) covers `CrystalTitleBar`. |
| Show a program running in a terminal | [Terminal](terminal.md) covers `CrystalTerminal`. |
| Cover the window while the program loads | [Splash screen](splash.md) covers `SplashScreen`. |
| Notify the user outside the main window | [Toast notifications](toasts.md) covers delivery, interactions, and platform differences. |

Crystal components use Topaz's desktop backends. They do not remove the need for a GUI session, and controls that wrap native editing still rely on the host's input, fonts, and focus behavior. Test interactive behavior on the platforms listed in the [Core.GUI compatibility table](../../core-library/graphical-user-interface/index.md).

## Modules by task

| Task | Modules |
|---|---|
| Build forms and menus | `Buttons`, `Boxes`, `Menus`, `Hints`, `Sliders`, `Status` |
| Organize application commands and panels | `Toolbars`, `Ribbon`, `Docking`, `Gallery` |
| Present and edit data or documents | `Views`, `Editor`, `Documents`, `RichText`, `RichLayout` |
| Show pictures and media | `Images`, `VideoViews`, `Media` |
| Ask the user | `Dialogs` |
| Connect events to methods | `Forms` |
| Share styling, resources, or layout logic | `Themes`, `Resources`, `Design`, `Attributes`, `Math` |
| Window chrome, terminals and startup | `TitleBar`, `Terminal`, `Splash` |
| Show desktop notifications with actions, input, or progress | [`Toasts`](toasts.md) |

## Shared design features

See [Crystal.Design Features](design.md) for the shared `Designable`, `ElementProps`, and `EventSource` members. Those features declare properties and methods used by several controls, including `CrystalButton`.

## `CrystalButton` component

`Crystal.Buttons.CrystalButton` is a styled component. Unlike the native button's `Text` property, Crystal's button uses `Caption`. The constructor below sets an initial caption.

```topaz
use Core.GUI(Window, Application);
use Crystal.Buttons(CrystalButton);

var MainWindow := Window();
MainWindow.Title := 'Crystal example';
MainWindow.AddElement(CrystalButton.New('Refresh'));
MainWindow.Show();
Application.Run();
```

The window displays a button labeled **Refresh**. The label does not attach an action. Register a click handler when the button should update application state. This example requires a working desktop backend.

![A "Crystal example" window containing a single button labeled Refresh](../../../assets/images/examples/crystal-button.png){ .screenshot loading=lazy width=360 }


### `CrystalButton.New(Caption: String): CrystalButton`

Create and initialize a styled button with the given label. Attach it to a container before displaying the window.

### `CrystalButton.Caption: String`

Read or change the visible label. Writing the property invalidates the control so it can redraw. Use the `Name` property from `Designable` for a design-time identifier instead.

### `CrystalButton.Kind: String`

Select a visual variant such as `standard`, `accent`, or `subtle`. This changes styling rather than assigning a click action.

### `CrystalButton.Enabled: Boolean`

Control whether the button can be activated. When false, `Activate()` does not run the callback or change its toggle state.

### `CrystalButton.Toggle: Boolean` and `CrystalButton.Checked: Boolean`

Set `Toggle` to make activation flip the `Checked` value. Read `Checked` for the state or write it to set the state programmatically. Assigning `Checked` changes the state without invoking `OnClick`.

### `CrystalButton.Activate()`

Run the button's activation behavior. If enabled and configured as a toggle, update `Checked` before invoking the `OnClick` callback, if assigned. This method returns no value.

### `CrystalButton.SetGraphic(Graphic)`

Assign a `Core.GUI.Graphic` to display on the button.

Use a regular button for a one-time command. Use a toggle button or check box if the user needs to see whether a setting is on or off. See [GUI Events](../../core-library/graphical-user-interface/events.md) for callback conventions.
