---
tags:
    - Standard Library
    - Core Library
    - Networking
---

# HTTP Networking

Use `Core.Net` to send HTTP requests or download a response to a file. These are HTTP operations, not a portable raw socket interface.

| Member | Behavior |
|---|---|
| `Request(Method, URL, Headers, Body)` | Blocks until the request finishes and returns a string array. |
| `Download(URL, Path)` | Writes a successful response to `Path` and returns a Boolean. Check it before opening the file. |
| `Start(Method, URL, Headers, Body)` | Starts a worker and returns its handle. |
| `IsDone(Handle)` | Tests whether the worker has finished. |
| `Response(Handle)` | Retrieves the result after completion. |
| `Release(Handle)` | Waits for a worker if necessary, then releases its handle. Returns `false` for an invalid handle. |

Pass headers as strings in `Name: Value` form. The result elements are `[status, body, headers]`. The status is text, including `'-1'` on transport failure. In that case, the body slot contains the failure message. An HTTP error status such as `404` is a response and is distinct from a transport failure.

When using a worker, check `IsDone` before calling `Response`. A response requested before completion returns `['-1', '', '']`, as does a response for an invalid handle. `Release` is cleanup, not cancellation.

```topaz
use Core.Net(Request);

var Headers: array of String;
Headers.Add('Accept: text/html');
var Reply := Request('GET', 'https://example.com/', Headers, '');
if Reply[0] = '-1' then
  PrintLine('Request failed: ', Reply[1])
else
  PrintLine('HTTP status: ', Reply[0]);
```

For HTTPS requirements, see [TLS](ssl.md). For server-side `Listen`, `Next`, `Respond`, and `Stop`, see [Local HTTP Server](http-server.md).