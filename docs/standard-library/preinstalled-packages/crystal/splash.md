---
description: Show the application icon while the program loads.
tags:
    - Standard Library
    - GUI
---

# Crystal Splash Screen

`SplashScreen` from `Crystal.Splash` opens the window at once with the application icon in the middle, loads the program behind it, and then fades away. `Show()` takes the place of `Window.Show()`.

```topaz
use Core.GUI(Window, Panel, TextLabel, Application);
use Crystal.Splash(SplashScreen);

var MainWindow := Window();
var Root := Panel();
Root.Update(#['Width': '100%', 'Height': '100%']);
MainWindow.AddElement(Root);

var Splash := SplashScreen();
Splash.Title := 'Trip planner';
Splash.Show(MainWindow, Root, ^function();
  var Ready := TextLabel();
  Ready.Text := 'Loaded';
  Root.AddChild(Ready);
end);
Application.Run();
```

## Members

| Member | Behavior |
|---|---|
| `Show(Window, Content, Load)` | Shows the window, runs `Load`, then reveals `Content`. |
| `Icon` | An image file, or a resource as `res:Name`. Without one, the first letter of `Title` is drawn. |
| `Title`, `IconSize`, `Background` | Appearance. A `Background` of `0` follows the theme. |
| `MinimumTime`, `FadeTime` | Shortest time on screen and fade length, in milliseconds. Defaults are `700` and `250`. |
| `Enabled` | When `False`, only shows the window and runs `Load`. |
| `OnFinished` | Called after the screen is gone. |
