---
description: Reusable file, folder, color, font, message and print dialogs with events and validation.
tags:
    - Standard Library
    - GUI
---

# Dialogs

`Crystal.Dialogs` wraps the [native dialogs](../../core-library/graphical-user-interface/dialogs.md) in components. A component keeps its settings between uses, can check the answer before it closes, and can be placed on a form in the [Visual IDE](../../../tools/visual-ide/window-designer.md). For a single question in a script, call `Core.Dialogs` directly.

```topaz
use Crystal.Dialogs(OpenFileDialog);

var Open := OpenFileDialog();
Open.Title := 'Open a picture';
Open.Filter := 'Pictures|*.png;*.jpg|All files|*.*';
if Open.Execute() then PrintLine(Open.FileName);
```

`Execute` shows the dialog and returns `true` when the user confirms it.

## Members of every dialog

| Member | Description |
|---|---|
| `Title: String` | The caption of the dialog. |
| `Execute(): Boolean` | Shows the dialog and waits for the answer. |
| `Accepted: Boolean` | The result of the last `Execute`. |
| `OnShow` | Runs before the dialog opens. |
| `CanAccept` | Runs when the user confirms. Return `false` to show the dialog again. |
| `OnAccept`, `OnCancel` | Run after the dialog closes. |

These events take no parameters.

## Dialog types

| Component | Settings | Result |
|---|---|---|
| `OpenFileDialog` | `Filter`, `InitialFolder`, `RememberFolder`, `MultiSelect` | `FileName`, `Files` |
| `SaveFileDialog` | `Filter`, `InitialFolder`, `RememberFolder`, `DefaultExtension` | `FileName` |
| `FolderDialog` | `MultiSelect` | `Folder`, `Folders` |
| `ColorDialog` | `Color` | `Color` |
| `FontDialog` | `FontName`, `FontSize`, `Bold`, `Italic` | The same properties |
| `MessageDialog` | `Text`, `Detail`, `Buttons`, `DefaultButton`, `CancelButton` | `Button` |
| `PrintDialog` | `Copies`, `FromPage`, `ToPage` | `Printer` and the same properties |

`Filter` lists pairs of a label and a pattern, separated by `|`. With `RememberFolder` on, which is the default, the next dialog opens in the folder used last.

`PrintDialog` returns the choices of the user. It doesn't print.

## Ask a question

`MessageDialog.Buttons` holds the captions separated by `|`. `Button`, `DefaultButton` and `CancelButton` are zero-based positions in that list.

```topaz
use Crystal.Dialogs(MessageDialog);

var Ask := MessageDialog();
Ask.Title := 'Contacts';
Ask.Text := 'Save changes?';
Ask.Detail := 'Changes you do not save are lost.';
Ask.Buttons := 'Save|Discard|Cancel';
Ask.CancelButton := 2;
if Ask.Execute() then
  if Ask.Button = 0 then PrintLine('save')
  else PrintLine('discard');
```

## Check the answer

This dialog stays open until the user picks a name without spaces:

```topaz
use Core.Text(Find);
use Crystal.Dialogs(SaveFileDialog);

var Save := SaveFileDialog();
Save.DefaultExtension := 'txt';
Save.CanAccept := ^function(): Boolean;
  Result := Find(Save.FileName, ' ', 0) < 0;
end;
if Save.Execute() then PrintLine(Save.FileName);
```
