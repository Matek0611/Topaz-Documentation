---
description: Animate the properties of GUI controls, choose easing functions and run custom animations.
tags:
    - Standard Library
    - Core Library
    - GUI
---

# Animations

Every control can animate its own properties. Call `Animate` with a property, a target value and a duration, and the control moves there from its current value. For values that don't belong to a control, use the `Animation` component.

## Animate a property

```topaz
use Core.GUI(Window, Panel, Application as App);

var MainWindow := Window();
MainWindow.Title := 'Animation';
MainWindow.Resize(420, 160);

var Bar := Panel();
Bar.Update(#['Left': 24, 'Top': 48, 'Width': 40, 'Height': 40, 'Position': 'absolute',
  'Background': $3574F0FF, 'Radius': 8]);
MainWindow.AddElement(Bar);
MainWindow.Show();

Bar.Animate('Width', 360, 600, 'ease-in-out');
Bar.Animate('Background', $2FA36BFF, 600);
App.Run();
```

The bar grows to 360 units and turns green in 600 milliseconds.

| Method | Behavior |
|---|---|
| `Animate(Property, Target, Duration[, Easing, Delay, Loops, Direction]): Boolean` | Animates from the current value. |
| `AnimateFrom(Property, Start, Target, Duration[, Easing, Delay, Loops, Direction]): Boolean` | Animates from a given value. |
| `StopAnimation([Property])` | Stops one animation, or all animations of the control. |
| `IsAnimating([Property]): Boolean` | Reports whether an animation is running. |

A property that can't be animated or an unknown easing raises an error. The control raises the `AnimationEnd` [event](events.md) when an animation finishes.

### Parameters

| Parameter | Meaning |
|---|---|
| `Duration` | Length in milliseconds. |
| `Easing` | How the speed changes. The default is `'ease'`. See [Easing functions](#easing-functions). |
| `Delay` | Time before the animation starts, in milliseconds. |
| `Loops` | How many times the animation runs. The default is `1`. A negative number repeats it until you stop it. |
| `Direction` | `'normal'`, `'reverse'`, `'alternate'` to reverse every second run, or `'alternate-reverse'`. |

### Properties you can animate

| Group | Properties |
|---|---|
| Size | `Width`, `Height`, `MinWidth`, `MinHeight`, `MaxWidth`, `MaxHeight` |
| Position | `Left`, `Top`, `Right`, `Bottom`, `ScrollX`, `ScrollY` |
| Spacing | `Gap`, `RowGap`, `Padding`, `Margin`, `FlexGrow`, `FlexShrink` |
| Appearance | `Opacity`, `Radius`, `BorderWidth`, `FontSize` |
| Color | `Background`, `BorderColor`, `Color` |
| Value | `Value` |

## Easing functions

| Easing | Effect |
|---|---|
| `linear` | Constant speed. |
| `ease` | Starts quickly and slows down. |
| `ease-in` | Starts slowly. |
| `ease-out` | Ends slowly. |
| `ease-in-out` | Starts and ends slowly. |
| `step-start`, `step-end` | Jumps at the start or at the end. |
| `steps(n[, position])` | Moves in `n` jumps. The position is `jump-start`, `jump-end`, `jump-none` or `jump-both`. |
| `cubic-bezier(x1, y1, x2, y2)` | A curve with two control points. |
| `linear(...)` | A list of points joined with straight lines. |

The names and the notation match the CSS easing functions.

## Custom animations

`Animation` produces a value over time and passes it to a function. Use it to animate a custom drawing or several controls together.

```topaz
use Core.GUI(Window, Animation, Application as App);

var MainWindow := Window();
MainWindow.Title := 'Countdown';
MainWindow.Resize(320, 120);

var Fade := Animation.New(400);
Fade.AddKeyframe(0, 0).AddKeyframe(0.5, 100, 'ease-out').AddKeyframe(1, 50);
Fade.OnUpdate := ^@VarArgs function(Sender: auto, Value: Double): Boolean;
  MainWindow.Title := 'Value ' + String(Integer(Value));
  Result := true;
end;

MainWindow.Show();
Fade.Start();
App.Run();
```

| Member | Description |
|---|---|
| `Animation.New([Duration])` | Creates an animation with a duration in milliseconds. |
| `Start()`, `Stop()` | Start or stop the animation. |
| `Duration`, `Delay`, `Loops`, `Direction` | The same settings as for `Animate`. |
| `Easing`, `EasingFunction` | The name of an easing, or your own function. |
| `AddKeyframe(Progress, Value[, Easing])` | Adds a value at a point from `0` to `1`. Returns the animation, so calls can be chained. |
| `ClearKeyframes()` | Removes the keyframes. |
| `Value`, `Progress`, `Running` | The current state. |
| `OnUpdate(Sender, Value)` | Runs for each frame. |
| `OnEnd(Sender)` | Runs when the animation finishes. |

Without keyframes, the value goes from `0` to `1`.
