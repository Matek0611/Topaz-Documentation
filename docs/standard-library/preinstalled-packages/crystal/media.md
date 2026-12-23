---
description: Show pictures and video with Crystal controls, and connect playback commands to buttons and menus.
tags:
    - Standard Library
    - GUI
---

# Pictures and video

Crystal has a control for pictures, a video view with playback buttons, and ready-made playback actions for an interface of your own.

## `CrystalGraphicView`

`Crystal.Images.CrystalGraphicView` shows a picture from a file or a `Graphic`.

```topaz
use Core.GUI(Window, Application as App);
use Crystal.Images(CrystalGraphicView);

var MainWindow := Window();
MainWindow.Title := 'Picture';
MainWindow.Resize(480, 320);

var View := CrystalGraphicView();
View.Width := 440;
View.Height := 280;
View.CornerRadius := 12;
View.ImageFile := 'landscape.jpg';
if View.LastError <> '' then PrintLine(View.LastError);

MainWindow.AddElement(View);
MainWindow.Show();
App.Run();
```

| Member | Description |
|---|---|
| `ImageFile: String` | The file to show. |
| `Picture: Graphic` | The picture itself. Assign a `Graphic` to show one made in code. |
| `LoadFromFile(File)`, `Clear()` | Load or remove the picture. |
| `LastError: String` | Why the last file could not be loaded, or an empty string. |
| `Stretch: Boolean` | Fits the picture to the control. |
| `Proportional: Boolean` | Keeps the proportions while stretching. |
| `Center: Boolean` | Centers the picture. |
| `AutoSize: Boolean` | Fits the control to the picture. |
| `Opacity`, `CornerRadius`, `FillColor` | Transparency, rounded corners and the color behind the picture. |
| `OnPictureChanged` | Runs after the picture changes. |

A file that can't be loaded doesn't raise an error. Check `LastError`.

## `CrystalVideoView`

`Crystal.VideoViews.CrystalVideoView` plays a video and draws the playback controls over it. It uses the player from [`Core.Media`](../../core-library/graphical-user-interface/media.md), where the supported systems are listed.

```topaz
use Core.GUI(Window, Application as App);
use Crystal.VideoViews(CrystalVideoView);

var MainWindow := Window();
MainWindow.Title := 'Video';
MainWindow.Resize(800, 450);

var View := CrystalVideoView();
View.Width := 800;
View.Height := 450;
View.Poster := 'intro.png';
View.Subtitles := 'intro.srt';
View.VideoSource := 'intro.mp4';
MainWindow.AddElement(View);
MainWindow.Show();
App.Run();
```

### Playback

| Member | Description |
|---|---|
| `VideoSource: String` | The file to play. |
| `Play()`, `Pause()`, `TogglePlay()` | Control playback. |
| `SeekTo(Seconds)` | Moves to a position. |
| `AutoPlay`, `Loop`, `Muted` | Start by itself, repeat, or play without sound. |
| `Volume`, `PlaybackRate` | Loudness from `0` to `1`, and speed. |
| `Poster: String` | A picture shown before playback starts. |
| `Subtitles: String`, `CaptionsOn: Boolean` | A SubRip (`.srt`) or WebVTT (`.vtt`) file, and whether to show it. |
| `FullScreen`, `ToggleFullScreen()` | Fill the screen. |
| `Player: MediaPlayer` | The underlying player. |
| `LastError: String` | The last playback problem. |

### Controls

| Member | Description |
|---|---|
| `Controls: Boolean` | Whether the control bar is available. |
| `AutoHide: Boolean` | Hides the bar while the pointer is still. |
| `ClickToPlay: Boolean` | Lets a click on the picture play or pause. |
| `ShowPlayButton`, `ShowSeekBar`, `ShowTime`, `ShowVolume`, `ShowSpeed`, `ShowLoop`, `ShowOptions`, `ShowFullScreen` | Show or hide each part. |
| `SeekStep: Double` | How far the arrow keys move, in seconds. |
| `BarColor`, `TextColor`, `AccentColor`, `ButtonSize`, `BarHeight` | Appearance. |

Add your own commands with `AddButton(Caption, OnClick)` for the bar or `AddMenuItem(Caption, OnClick)` for the options menu. Both return an index that you can pass to `SetButtonCaption(Index, Caption)`. `ClearButtons()` removes them.

### Keyboard

| Key | Action |
|---|---|
| ++space++ or ++k++ | Play or pause |
| ++left++, ++right++ | Seek |
| ++up++, ++down++ | Change the volume |
| ++m++ | Mute |
| ++c++ | Show or hide subtitles |
| ++f++ | Full screen |
| ++escape++ | Leave full screen |

### Events

`OnLoaded`, `OnPlay`, `OnPause`, `OnTimeUpdate`, `OnEnded`, `OnError` and `OnButtonClick`. See [Forms and event handlers](forms.md) for connecting them.

## `MediaActions`

`Crystal.Media.MediaActions` turns a player into [actions](../../core-library/graphical-user-interface/actions-and-menus.md) for buttons, menus and shortcuts.

| Member | Description |
|---|---|
| `MediaActions.New(Player)` | Creates the actions for a `MediaPlayer`. |
| `PlayPause`, `Stop`, `Mute` | Actions for playback and sound. |
| `Back`, `Forward` | Actions that move 10 seconds. |
| `SeekBy(Seconds)` | Moves the position and keeps it inside the media. |
| `Refresh()` | Updates captions and check marks. Call it after you change the player in code. |
