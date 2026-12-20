---
tags:
    - Standard Library
    - Core Library
    - GUI
---

# Graphics and Custom Drawing

`Graphic` owns image data. `Canvas` is the drawing surface for an image or an active control paint operation. Use `Image.Source` to display an existing `Graphic`. Derive a component from `CustomControl` when the control itself must draw its appearance in response to paint events.

## `Graphic`

| Member | Behavior |
|---|---|
| `Graphic.New(Width, Height): Graphic` | Creates an offscreen surface with the given dimensions. Draw on its `Canvas` before displaying or saving it. |
| `Graphic.New(Path): Graphic`, `Load(Path)` | Load a local image when creating a graphic or replace the data in an existing one. An unreadable or unsupported file can raise an error. |
| `LoadFromBytes(Bytes)`, `LoadFromBase64(Text)`, `LoadFromHex(Text)`, `LoadFromText(Text)` | Decode an image supplied by the program instead of opening a file. Use `LoadFromText()` for SVG markup. |
| `SaveToFile(Path)`, `SaveToBytes([Extension])` | Encode the image to a file or return its encoded bytes. Pass an extension to choose the byte format explicitly. |
| `SaveToBase64(): String`, `SaveToHex(): String` | Return an encoded image as text for embedding or transport. |
| `Width`, `Height`, `Canvas` | Read the image dimensions or draw on the image's own surface. |

## `GraphicList`

Use `GraphicList` when several rows or nodes need to reuse a collection of images. `Add(Graphic)` returns an index. `AddNamed(Graphic, Name)` also registers a lookup name you can pass to `IndexOf(Name)`. `Get(Index)` retrieves an image, `Replace(Index, Graphic)` changes one slot, and `Remove(Index)` or `Clear()` removes entries. `Count` reports how many entries are available. An image index is not the ID of the row or node displaying it.

## `Canvas`

Colors written as hexadecimal literals use the order `$RRGGBBAA`, with alpha last. Coordinates below are relative to the canvas before any transforms you apply.

| Operation | Members |
|---|---|
| Fill and outline | `FillRect(X, Y, W, H, Color[, Radius])`, `StrokeRect(X, Y, W, H, Color[, Width, Radius])`, `FillEllipse(X, Y, W, H, Color)` |
| Lines and paths | `DrawLine(X1, Y1, X2, Y2, Color[, Width])`, `BeginPath()`, `MoveTo(X, Y)`, `LineTo(X, Y)`, `ClosePath()`, `FillPath(Color)`, `StrokePath(Color[, Width])` |
| Compose images | `DrawImage(Image, X, Y, Width, Height, Opacity)`. The destination rectangle can be different from the source image size. |
| Draw in gray | `DrawGrayImage(Image, X, Y, Width, Height, Opacity)` draws an image without its colors, for example for a disabled command. |
| Draw or measure text | `DrawText(Text, X, Y, W, H, Color[, Size, Align, VAlign, Font])` draws text in a rectangle. `MeasureRun(Text, Font)` returns a width for its text run. |
| Isolate drawing state | `Save()` before changing transforms, opacity, or clipping. `Restore()` afterwards so later drawing does not inherit those changes. `Rotate(Radians)` uses radians. |

### Example: draw an offscreen marker

```topaz
use Core.GUI(Graphic);

var Marker := Graphic.New(32, 24);
Marker.Canvas.FillRect(0, 0, 32, 24, $F5F5F5FF);
Marker.Canvas.FillEllipse(8, 4, 16, 16, $CC3344FF);
PrintLine(Marker.Width = 32, ' ', Marker.Height = 24);
```

The output is `true true`. No window opens. Assign `Marker` to an image control's `Source` to display it, or call `Marker.SaveToFile('marker.png')` to save it.

To see the marker, show it in an `Image` control. The `Source` property accepts the graphic, and the control's size is set separately:

```topaz
use Core.GUI(Window, Panel, Image, Graphic, Application as App);

var Marker := Graphic.New(160, 120);
Marker.Canvas.FillRect(0, 0, 160, 120, $F5F5F5FF, 12);
Marker.Canvas.FillEllipse(30, 15, 90, 90, $CC3344FF);
Marker.Canvas.StrokeRect(4, 4, 152, 112, $1F5BBFFF, 3, 12);

var View := Image();
View.Source := Marker;
View.Update(#['Width': 160, 'Height': 120]);

var MainWindow := Window();
MainWindow.Title := 'Canvas marker';
var Content := Panel();
Content.Update(#['Display': 'flex', 'Padding': 16]);
Content.AddChild(View);
MainWindow.AddElement(Content);
MainWindow.Show();
App.Run();
```

![A "Canvas marker" window showing a light rounded rectangle with a blue outline and a red circle, drawn on a Graphic](../../../assets/images/examples/gui-canvas-marker.png){ .screenshot loading=lazy }


## `CustomControl` callbacks

Implement `Paint(Surface: Canvas)` on a component that derives from `CustomControl`. Read the control's state and paint it using the provided surface. A canvas received during a control paint callback is valid only for that drawing operation. Do not retain it for use in another handler. Update the control's state in input callbacks and request a new paint with `Invalidate()` instead.

The component can also implement callbacks such as `MouseDown((X, Y, Buttons): Integer)`, `Click((X, Y): Integer, ClickCount: Integer)`, `Resize((Width, Height): Integer)`, and `AnimationFrame()`. `RequestAnimationFrame()` schedules animation work without polling in a loop that blocks the GUI.
