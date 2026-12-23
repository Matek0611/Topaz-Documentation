---
description: Play audio and video with Core.Media and show video in a window.
tags:
    - Standard Library
    - Core Library
    - GUI
---

# Media playback

`Core.Media` plays audio and video files. `MediaPlayer` controls playback, with or without a window. `Core.GUI.VideoView` shows the picture of a player.

:::compatibility
{
  "Windows": [
    {"feature": "Media playback", "support": "full", "version": "Media Foundation", "timeline": [[true, "Plays the formats supported by the codecs of the system.", ""]]}
  ],
  "macOS": [
    {"feature": "Media playback", "support": "full", "version": "System media framework", "timeline": [[true, "Plays the formats supported by the system.", ""]]}
  ],
  "Linux": [
    {"feature": "Media playback", "support": "full", "version": "GStreamer", "timeline": [[true, "Needs GStreamer with its good and libav plugins.", ""]]}
  ]
}
:::

## Play a file

```topaz
use Core.Media(MediaPlayer);

try
  var Player := MediaPlayer.New('chime.mp3');
  Player.Volume := 0.5;
  Player.Play();
  Player.Wait();
except of ERuntimeException as Problem:
  PrintLine('Cannot play the file: ', Problem.&Message);
end;
```

A console program has no event loop, so call `Wait` to let the player work until the end. In a GUI application, the loop does this for you.

## `MediaPlayer`

### Methods

| Method | Behavior |
|---|---|
| `MediaPlayer.New([Source])` | Creates a player and loads a file if you name one. |
| `Load(Source)` | Loads another file. A missing file raises an error. |
| `Play()`, `Pause()` | Start or pause playback. |
| `Stop()` | Stops playback. |
| `Close()` | Releases the file. |
| `Wait([Seconds]): Boolean` | Waits until the end of the media or for the given time. Returns `true` if playback has ended. Returns at once while paused. |
| `Update(): Boolean` | Processes pending events once. Use it in your own loop in place of `Wait`. |

### Properties

| Property | Type | Description |
|---|---|---|
| `Source` | `String` | The loaded file. Read-only. |
| `CurrentTime` | `Double` | The position in seconds. Assign it to seek. |
| `Duration` | `Double` | The length in seconds. Read-only. |
| `Volume` | `Double` | From `0` to `1`. Other values are limited to this range. |
| `PlaybackRate` | `Double` | The speed. `1` is normal. |
| `Muted`, `Loop` | `Boolean` | Silence the sound, or start again at the end. |
| `Paused`, `Ended`, `Loaded` | `Boolean` | The current state. Read-only. |
| `VideoWidth`, `VideoHeight` | `Integer` | The picture size in pixels. `0` for audio. Read-only. |

### Events

Assign a function to `OnLoaded`, `OnPlay`, `OnPause`, `OnTimeUpdate` or `OnEnded`. `OnError` receives the error text.

## Show a video

`VideoView` is a control with its own player in `Player`. Set `Source` to load a file. The picture keeps its proportions and fits inside the control.

```topaz
use Core.GUI(Window, VideoView, Application as App);

var MainWindow := Window();
MainWindow.Title := 'Video';
MainWindow.Resize(800, 450);

var View := VideoView();
View.Update(#['Width': '100%', 'Height': '100%']);
MainWindow.AddElement(View);
MainWindow.Show();

View.Source := 'intro.mp4';
View.Player.Play();
App.Run();
```

The control also raises the [media events](events.md#media). For a view with playback buttons, use the [Crystal video view](../../preinstalled-packages/crystal/media.md).
