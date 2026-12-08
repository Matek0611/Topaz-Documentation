---
tags:
    - Standard Library
    - Core Library
    - GUI
    - Development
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
MainWindow.AddChild(Content);

MainWindow.Show();
App.Run();
```

The window displays a **Ready** label in a panel with padding. Use direct properties for individual changes and `Update` with a property map to configure related settings together. Attach children to the container responsible for their layout rather than relying on construction order to make them appear.

