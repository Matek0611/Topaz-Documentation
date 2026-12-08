---
tags:
    - Standard Library
    - Core Library
---

# Settings Storage

`Core.Storage` keeps small string preferences in a file associated with an application identifier. Use a stable identifier across releases and keep defaults in the application.

| Function | Behavior |
|---|---|
| `Read(App, Key, Default)` | Reads the key or returns `Default`. A stored empty string is a valid value. The fallback does not distinguish a missing setting from an unreadable store. |
| `Write(App, Key, Value)` | Persists the string and reports whether saving succeeded. |
| `Remove(App, Key)` | Removes the key and reports whether saving succeeded, not whether the key existed. |
| `Keys(App)` | Returns the stored keys. |
| `FilePath(App)` | Returns the path used for that application's store. |

```topaz
use Core.Storage(Read, FilePath);

const AppId := 'example.topaz.viewer';
PrintLine(Read(AppId, 'theme', 'system'));
PrintLine(FilePath(AppId));
```

With no saved theme, the first line is `system`. The example does not write settings. This store is for preferences, not credentials. Values are not encrypted, and the API does not provide transactional updates for concurrent writers.
