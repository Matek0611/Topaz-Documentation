---
description: Show messages, ask questions and let people choose files, colors and fonts.
tags:
    - Standard Library
    - Core Library
    - GUI
---

# Native Dialogs

`Core.Dialogs` presents dialogs on the main thread. File dialogs return selections rather than opening or writing the selected files. Pass an options map with keys such as `Title`, `Path`, or `Owner`. `Owner` must be an initialized GUI window. Dialogs validate option types and reject unsupported combinations.

| Task | Functions and result fields |
|---|---|
| Choose a file or folder | `OpenFile`, `SaveFile`, `OpenFolder`, `SaveFolder`. Use `Path` for the first selection or `Paths` for all selections. |
| Pick a color or font | `Color`, `Font`. Read the chosen `Color` or the font fields. |
| Ask for an action | `&Task`. Read the zero-based `Button` index. |
| Request print settings or local authentication | `Print`, `Authenticate`. Availability depends on the backend. |

```topaz
use Core.Dialogs(OpenFile);

var Selection := OpenFile(#['Title': 'Choose a document',
  'Filter': 'Topaz source|*.tpz|All files|*']);
if Selection['Accepted'] then
  PrintLine(Selection['Path'])
else
  PrintLine(Selection['Status']);
```

Use `Accepted` to decide whether to use the selected value. On dismissal, read `Status` if you need to distinguish different outcomes. A bad option or unavailable native operation can instead raise an exception. `Print` collects settings but does not print the document. `Authenticate` delegates to the operating system and does not collect an application password.

## Options by dialog family

| Family | Input options | Result fields |
|---|---|---|
| File and folder | `Path` supplies an initial location. `Filter` groups labels and patterns in pairs such as `Topaz source\|*.tpz`. Use `Multiple: true` for a multi-selection open dialog and `DefaultExtension` for save dialogs. | `Path` is the first result or an empty string. `Paths` is the full array. Opening and saving remain the caller's responsibility. |
| Color and font | Supply `Color` as a packed color value or initialize the font from `FontName`, `FontSize`, `Bold`, and `Italic`. | Read the matching fields from the accepted result. Assigning a result to a control or canvas is a separate step. |
| Task | `Text` and `Detail` explain the decision. Pass an array of labels in `Buttons` and zero-based indexes in `DefaultButton` and `CancelButton`. | `Button` identifies the choice. Check `Accepted` before treating the selection as confirmation. |
| Print | `Copies`, `FromPage`, and `ToPage` provide initial numeric settings. | `Printer`, `Copies`, `FromPage`, and `ToPage` report the selected settings. |

Use `Owner` when a dialog must be associated with an existing window. `OwnerParent: true` uses the owner's parent instead and requires an `Owner`. Do not pass an already disposed window. Option names are case-insensitive, but duplicates and unknown keys raise errors. Use a single spelling for each key in an options map.

## Platform compatibility

:::compatibility
{
  "Windows": [
    {"feature": "File and folder dialogs", "support": "full", "version": "Win32"},
    {"feature": "Color and font dialogs", "support": "full", "version": "Win32"},
    {"feature": "Task dialog", "support": "full", "version": "Win32"},
    {"feature": "Print dialog", "support": "full", "version": "Win32"},
    {"feature": "Authenticate dialog", "support": "full", "version": "Win32"}
  ],
  "macOS": [
    {"feature": "File and folder dialogs", "support": "full", "version": "Cocoa"},
    {"feature": "Color and font dialogs", "support": "full", "version": "Cocoa"},
    {"feature": "Task dialog", "support": "full", "version": "Cocoa"},
    {"feature": "Print dialog", "support": "full", "version": "Cocoa"},
    {"feature": "Authenticate dialog", "support": "full", "version": "Cocoa"}
  ],
  "Linux": [
    {"feature": "File and folder dialogs", "support": "full", "version": "GTK 3"},
    {"feature": "Color and font dialogs", "support": "full", "version": "GTK 3"},
    {"feature": "Task dialog", "support": "full", "version": "GTK 3"},
    {"feature": "Print dialog", "support": "no", "version": "Not supported. Raises an error"},
    {"feature": "Authenticate dialog", "support": "no", "version": "Not supported. Raises an error"}
  ]
}
:::

For dialogs that keep their settings and check the answer, see [Crystal.Dialogs](../../preinstalled-packages/crystal/dialogs.md).
