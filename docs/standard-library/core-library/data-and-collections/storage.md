---
description: Core.Storage keeps small string preferences in a per-application file.
tags:
    - Standard Library
    - Core Library
---

# Settings Storage

`Core.Storage` keeps small string preferences in a per-application file. Use it for things such as a theme name, a window layout or the last opened folder. It is not a database and not a place for secrets.

```topaz
use Core.Storage(Read, Write, Remove, Keys, FilePath);
```

## How it works

Every application picks an **application identifier**, a string such as `example.topaz.viewer`. Each identifier gets its own file in the per-user data folder, so two programs never see each other's settings. On Windows that is `%LOCALAPPDATA%\topaz\<identifier>.cfg`. `FilePath` returns the exact path on the current system.

All keys and values are strings. Convert numbers and booleans yourself when you read and write them.

## Functions

### `Read`

```text
Read(App: String, Key: String, Default: String): String
```

Returns the stored value for `Key`, or `Default` when the key has no value.

- A stored empty string is a real value. `Read` returns `''`, not the default.
- A missing key and an unreadable store look the same to the caller. Both return `Default`.

### `Write`

```text
Write(App: String, Key: String, Value: String): Boolean
```

Stores the value and saves the file. Returns `true` when saving succeeded. Writing an existing key replaces its value.

### `Remove`

```text
Remove(App: String, Key: String): Boolean
```

Deletes the key and saves the file. The result reports whether **saving** succeeded. It does not tell you whether the key existed, so removing a key that is not there also returns `true`.

### `Keys`

```text
Keys(App: String): array of String
```

Returns the keys currently stored for the application, in the order they were written.

### `FilePath`

```text
FilePath(App: String): String
```

Returns the path of the file used for that application's store. It does not create the file.

## Examples

### Save and load a setting

```topaz
use Core.Storage(Read, Write, Remove, Keys);

const AppId := 'example.topaz.doccheck';

Write(AppId, 'theme', 'dark');
PrintLine(Read(AppId, 'theme', 'system'));

PrintLine(Read(AppId, 'language', 'en'));   // never written: the default
Remove(AppId, 'theme');
```

```text
dark
en
```

### An empty value is still a value

```topaz
use Core.Storage(Read, Write, Remove);

const AppId := 'example.topaz.doccheck';

Write(AppId, 'nickname', '');
PrintLine('[', Read(AppId, 'nickname', 'anonymous'), ']');
Remove(AppId, 'nickname');
```

```text
[]
```

If you want an empty string to mean "use the default", test for it yourself:

```topaz
use Core.Storage(Read);

var Name := Read('example.topaz.doccheck', 'nickname', '');
if Name = '' then
    Name := 'anonymous';
PrintLine(Name);
```

```text
anonymous
```

### Store numbers and booleans

Settings are strings. Wrap the conversion in two small helpers so the rest of the program does not repeat it.

```topaz
use Core.Storage(Read, Write, Remove);

const AppId := 'example.topaz.doccheck';

Write(AppId, 'volume', '80');
Write(AppId, 'muted', 'false');

var Volume := Integer(Read(AppId, 'volume', '50'));
var Muted := Read(AppId, 'muted', 'false') = 'true';
PrintLine(Volume + 10);
PrintLine(Muted);

Remove(AppId, 'volume');
Remove(AppId, 'muted');
```

```text
90
false
```

### List and clear everything

```topaz
use Core.Storage(Write, Remove, Keys);

const AppId := 'example.topaz.doccheck';

Write(AppId, 'a', '1');
Write(AppId, 'b', '2');
PrintLine(Keys(AppId));

for var Key in Keys(AppId) do
    Remove(AppId, Key);
PrintLine(Keys(AppId));
```

```text
[`a`, `b`]
[]
```

## Limits and cautions

- Values are stored as plain text. **Never store passwords, tokens or other credentials.**
- There are no transactions. If two processes write the same application's file at once, the last save wins.
- Keep the identifier stable between releases. Changing it makes the old settings unreachable.
- Treat `false` from `Write` or `Remove` as "the change was not saved" (for example a read-only or full disk) and tell the user if it matters.

## See also

- [Files](../files-streams-and-console/files.md) for reading and writing arbitrary files
- [JSON](json.md) for structured data
- [`System` module](../operating-system-services/system-object.md)
