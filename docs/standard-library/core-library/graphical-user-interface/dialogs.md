---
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

:::compatibility
{
  "Windows": [{"feature": "Print and Authenticate dialogs", "support": "partial", "version": "Native services required"}],
  "macOS": [{"feature": "Print and Authenticate dialogs", "support": "partial", "version": "Native services required"}],
  "Linux": [{"feature": "Print and Authenticate dialogs", "support": "no", "version": "Not implemented in GTK backend"}]
}
:::
