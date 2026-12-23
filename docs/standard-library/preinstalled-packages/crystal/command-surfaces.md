---
description: Toolbars, ribbons and status bars.
tags:
    - Standard Library
    - GUI
---

# Crystal Toolbars, Status Bars, and Ribbons

Choose a toolbar for a short set of commands, a ribbon to divide commands into pages and groups, and a status bar for passive state or occasional status actions. Text and state belong to the item or part returned by the builder method, not to the containing bar.

## `CrystalToolBar`

Import from `Crystal.Toolbars`. Each builder returns a `ToolBarItem`, so you can set its properties or install its callback immediately.

| Member | Behavior |
|---|---|
| `AddButton(Caption[, Icon])`, `AddToggle(Caption[, Icon])` | Create a command or a stateful command. Inspect or assign `Checked` for a toggle. |
| `AddDropDown(Caption, Options)` | Creates a dropdown from an array of strings. Its `Selected` field holds the selection text. |
| `AddLabel(Caption)`, `AddSeparator()` | Add presentation items rather than standalone commands. |
| `Items`, `LastItem` | Read the item collection or the last item reference. Save the builder's return value instead of relying on `LastItem` after more items are added. |
| `LabelPosition`, `Dense`, `IconSize`, `Dock` | Configure the presentation. Keep these separate from an item's `Enabled` and `Visible` state. |
| `Activate(Item)`, `Clear()` | Request activation or remove all items. Use `Clear()` before rebuilding the bar from a new set of commands. |

Assign `OnClick` on a `ToolBarItem` for its own command. Set `Hint` for supplemental help and use `Enabled` if the command is temporarily unavailable.

## `CrystalStatusBar`

Import from `Crystal.Status`. A status bar can contain several parts. Set a part's `Text`, `Value`, or `Visible` rather than recreating the whole bar for every update.

| Member | Behavior |
|---|---|
| `AddText(Text): StatusBarPart` | Adds a status label. The bar's `Text` property is a convenience for its first text part. |
| `AddLink(Text): StatusBarPart` | Adds an interactive part. Assign its `OnClick` to handle activation. |
| `AddProgress(Value): StatusBarPart` | Adds a progress indicator. Update `Value` as work progresses. |
| `AddSeparator(): StatusBarPart`, `Clear()` | Separate adjacent parts or remove all parts. |
| `Parts`, `LastPart` | Read the parts or last part. Keep the specific result from `AddText()` or another builder for later updates. |
| `Dock`, `ShowBorder`, `Dense`, `SizeGrip` | Configure placement and presentation without changing the contents. |

## `Ribbon`, `RibbonPage`, `RibbonGroup`, and `RibbonItem`

Import from `Crystal.Ribbon`. Build the hierarchy in order: ribbon, page, group, then items. `Ribbon.AddPage(Name): RibbonPage` creates a page. `RibbonPage.AddGroup(Name): RibbonGroup` creates a group on that page.

`RibbonGroup` has `AddButton(Caption)`, `AddLargeButton(Caption)`, `AddCheckBox(Caption[, Checked])`, `AddDropDown(Caption)`, and `AddSeparator()`. These return a `RibbonItem`. Attach an `OnClick` to a command item. Use `Add(Item)` to add an item you already configured. Read the current zero-based page index through `Ribbon.PageIndex` or call `SelectPage(Index)` to switch pages. `ClearPages()` removes the page collection when rebuilding the ribbon.

### Example: build a ribbon page

```topaz
use Core.GUI(Application, Window);
use Crystal.Ribbon(Ribbon);

var Host := Window();
Host.Title := 'Trip planner';
var Commands := Ribbon();
var Trips := Commands.AddPage('Trips');
var Destinations := Trips.AddGroup('Destinations');
var Open := Destinations.AddLargeButton('Lublin');
Open.OnClick := ^function();
  PrintLine('Selected Lublin');
end;
Host.AddElement(Commands);
Host.Show();
Application.Run();
```

Select **Lublin** on the **Trips** page to print `Selected Lublin`. The ribbon owns the visual item. The application still decides what the command does.

![A "Trip planner" window with a ribbon showing the Trips page, a Lublin button, and a Destinations group](../../../assets/images/examples/crystal-ribbon.png){ .screenshot loading=lazy width=360 }

