---
description: Share one command between menus, buttons and shortcuts.
tags:
    - Standard Library
    - Core Library
    - GUI
---

# Actions and Menus

Use an `Action` when the same command belongs in more than one place. Use a `Menu` for commands in the window menu bar, and a `ContextMenu` for commands scoped to a control or [tray icon](tray-icons.md).

## `Action`

| Member | Behavior |
|---|---|
| `Action.New(Text[, Execute, Shortcut]): Action` | Creates a reusable command. Pass a GUI callback as `Execute` and assign the resulting action to an element's `Action` property or pass it to `ToolBar.AddAction()`. |
| `Text`, `Shortcut: String` | Set the command caption and key combination. Use readable shortcut text such as `'Ctrl+R'`. Test bindings on the target desktop. |
| `Enabled`, `Visible`, `Checked: Boolean` | Store the shared command state. Set it on the action rather than on every bound control. |
| `OnExecute`, `OnUpdate` | Set the command callback and the separate callback used to refresh its state. Keep updates short and avoid running the command from its update callback. |
| `Execute()`, `Update()` | Request command execution or a state refresh directly. |
| `Observe(Handler)` | Adds a handler that receives the action when its state changes. Use it to keep a custom control in step with the action. |
| `Detach(Element)` | Removes the association between this action and the element. |

### Example: attach one command to two controls

```topaz
use Core.GUI(Action, Button, ToolBar);

var Refresh := Action.New('Refresh', ^@VarArgs function(): Boolean;
  PrintLine('Refreshed');
  Result := true;
end);
var Button1 := Button();
Button1.Action := Refresh;
var Tools := ToolBar();
Tools.AddAction(Refresh);
Refresh.Execute();
```

The script prints `Refreshed` once without opening a window. In a visible window, attach the button and toolbar to the layout to give the user two ways to run the same command.

## `ActionList`

`ActionList()` holds a collection of commands. `Add(Action)` returns the supplied action, `Remove(Action)` removes it from the collection, and `Update()` requests a state refresh for the collection. Use it when several commands depend on the same application state, such as whether an editor currently has a selection.

## `Menu`, `ContextMenu`, and `MenuItem`

`Window.Menu` exposes the main menu for that window. `ContextMenu()` creates a separate menu. Both have `Add(Text[, Click, Parent, Shortcut]): MenuItem`. Omit `Parent` for a top-level entry or pass a previously returned `MenuItem` for a submenu. Pass `'-'` as the caption for a separator.

Call `ContextMenu.Attach(Target)` after adding entries to associate the menu with a visual element or tray icon. For the main menu, add entries through the window's `Menu` object and call `Clear()` on it to remove them all. Keep handles returned by `Add()` when a later operation needs to refer to a particular menu item.
