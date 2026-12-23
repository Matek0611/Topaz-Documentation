---
description: Create images and draw shapes, text and pictures on a canvas.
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

| Task | Members |
|---|---|
| Add images | `Add(Graphic)`, `AddNamed(Graphic, Name)`, `AddMasked(Graphic, Mask)`. `AddMultiple(List)` copies another list and returns the first new index. |
| Change the order | `Insert`, `Move`, `Exchange` |
| Draw an image | `Draw(Canvas, Index, X, Y[, Width, Height, Opacity])` |
| Combine two images | `SetOverlay(Index, Overlay)` draws a second image over the first. Pass `-1` to remove it. |

## `Canvas`

Colors written as hexadecimal literals use the order `$RRGGBBAA`, with alpha last. Coordinates below are relative to the canvas before any transforms you apply.

| Operation | Members |
|---|---|
| Fill and outline | `FillRect(X, Y, W, H, Color[, Radius])`, `StrokeRect(X, Y, W, H, Color[, Width, Radius])`, `FillEllipse(X, Y, W, H, Color)`, `StrokeEllipse(X, Y, W, H, Color[, Width])` |
| Gradients | `FillGradient(X, Y, W, H, Angle, From, To[, Radius])`. The angle is in degrees. `90` runs from left to right. |
| Styled boxes | `DrawBox(X, Y, W, H, Style)` draws a background and a border from a map of properties, such as `Background`, `BorderColor`, `BorderWidth`, `BorderStyle` and `Radius`. Add a side to a border property, as in `BorderTopColor`, to set one side. |
| Lines and paths | `DrawLine(X1, Y1, X2, Y2, Color[, Width])`, `BeginPath()`, `MoveTo(X, Y)`, `LineTo(X, Y)`, `QuadTo(CX, CY, X, Y)`, `CurveTo(C1X, C1Y, C2X, C2Y, X, Y)`, `ArcTo(CX, CY, Radius, Start, End)`, `ClosePath()`, `FillPath(Color)`, `StrokePath(Color[, Width])`. Arc angles are in radians and start at the right of the circle. |
| Compose images | `DrawImage(Image, X, Y, Width, Height, Opacity)`. The destination rectangle can be different from the source image size. |
| Draw in gray | `DrawGrayImage(Image, X, Y, Width, Height, Opacity)` draws an image without its colors, for example for a disabled command. |
| Draw or measure text | `DrawText(Text, X, Y, W, H, Color[, Size, Align, VAlign, Font])` draws text in a rectangle. `MeasureRun(Text, Font)` returns a width for its text run. |
| Measure text blocks | `MeasureTextSize(Text, Font[, MaxWidth])` returns the width and height of wrapped text. `MeasureWords(Text, Font)` returns the widths of its words. |
| Draw formatted text | `DrawRichText(Parts, X, Y, W, H[, Selection])` draws an array of maps. Each map is a run of text with the keys `Text`, `Color` and `Font`, and optional keys such as `Align`, `LineHeight` and `Decoration`. |
| Add a shadow | `SetShadow(Color, Blur, OffsetX, OffsetY)` applies to the shapes drawn after it. `ClearShadow()` turns it off. |
| Limit the drawing area | `ClipRect(X, Y, W, H[, Radius])`, `ClipPath()` |
| Transform | `Translate(X, Y)`, `Scale(X, Y)`, `Rotate(Radians)`, `SetOpacity(Opacity)` |
| Inspect the surface | `Width`, `Height` and `PixelRatio` are read-only. `IntersectsDirty(X, Y, W, H)` reports whether an area needs to be redrawn, so a control can skip the rest. |
| Isolate drawing state | `Save()` before changing transforms, opacity, or clipping. `Restore()` afterwards so later drawing does not inherit those changes. |

### Example: shadows, gradients and curves

This program draws three shapes on an image and saves it. It needs no window.

```topaz
use Core.GUI(Graphic);

var Picture := Graphic.New(560, 180);
var C := Picture.Canvas;
C.FillRect(0, 0, 560, 180, $FFFFFFFF, 0);

// Gradient card with a shadow
C.SetShadow($00000040, 12, 0, 4);
C.FillRect(24, 28, 150, 116, $FFFFFFFF, 12);
C.ClearShadow();
C.FillGradient(24, 28, 150, 116, 90, $3574F0FF, $7B3FE4FF, 12);

// Gauge made of two arcs
C.BeginPath();
C.ArcTo(280, 96, 52, 2.36, 7.07);
C.StrokePath($E3E6EBFF, 12);
C.BeginPath();
C.ArcTo(280, 96, 52, 2.36, 5.5);
C.StrokePath($2FA36BFF, 12);
C.DrawText('67%', 228, 76, 104, 40, $1F2430FF, 22, 'center', 'center');

// Curve
C.BeginPath();
C.MoveTo(390, 130);
C.CurveTo(430, 10, 480, 170, 530, 50);
C.StrokePath($E0632BFF, 4);

Picture.SaveToFile('canvas-shapes.png');
```

![A card with a gradient and a shadow, a ring gauge that shows 67 percent, and an orange curve](../../../assets/images/examples/canvas-shapes.png){ .screenshot loading=lazy }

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

![A "Canvas marker" window showing a light rounded rectangle with a blue outline and a red circle, drawn on a Graphic](../../../assets/images/examples/gui-canvas-marker.png){ .screenshot loading=lazy width=360 }


## `CustomControl` callbacks

Implement `Paint(Surface: Canvas)` on a component that derives from `CustomControl`. Read the control's state and paint it using the provided surface. A canvas received during a control paint callback is valid only for that drawing operation. Do not retain it for use in another handler. Update the control's state in input callbacks and request a new paint with `Invalidate()` instead.

The component can also implement callbacks such as `MouseDown((X, Y, Buttons): Integer)`, `Click((X, Y): Integer, ClickCount: Integer)`, `Resize((Width, Height): Integer)`, and `AnimationFrame()`. `RequestAnimationFrame()` schedules animation work without polling in a loop that blocks the GUI.
