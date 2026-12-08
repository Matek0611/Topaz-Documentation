---
tags:
    - Standard Library
    - Core Library
    - GUI
    - Development
---

# GUI Events

Assign an [anonymous event](../../../language-reference/composition-oriented-programming/events.md) to a key in a component's `Events` map. Use the event name defined by that component. The example installs a `click` handler and triggers it programmatically so the result is observable without entering the event loop.

```topaz
use Core.GUI(Button);

var Count := 0;
var Trigger := Button();
Trigger.Events['click'] := ^@VarArgs function(): Boolean;
  Count += 1;
  Result := true;
end;

Trigger.Fire('click');
PrintLine(Count);
```

The output is `1`. `@VarArgs` lets the callback receive arguments supplied by the event source. Do not assume that an application error event and a control click have the same arguments or use the return value in the same way.

Use `try` and `except` inside a callback to recover from expected failures. `Application.Events['error']` can handle errors that reach the application boundary. It is not a substitute for local cleanup in `finally`.
