---
description: Use Core.Net to send HTTP requests or save a response to a local file.
tags:
    - Standard Library
    - Core Library
    - Networking
---

# HTTP and HTTPS Client

Use `Core.Net` to send HTTP requests or save a response to a local file. The current interpreter source implements HTTP/1.1 over sockets. An `http://` URL uses plain HTTP and an `https://` URL uses [TLS](tls.md). These APIs do not expose raw sockets or negotiate HTTP/2 or HTTP/3.

## Send a request

| Member | Behavior |
|---|---|
| `Request(Method, URL, Headers, Body): array of String` | Blocks until the request finishes. Pass an array of header strings and a body string, including empty values when needed. |
| `Download(URL, Path): Boolean` | Makes a `GET` request and writes the response to `Path` only for a `2xx` status. Use it for file payloads instead of reading them through a text result. Check the return value before opening the file. |
| `Start(Method, URL, Headers, Body): Integer` | Starts a worker and returns a handle. Use it when the caller must keep doing work while the request runs. |
| `IsDone(Handle): Boolean` | Reports whether a valid worker has finished, including failed requests. |
| `Response(Handle): array of String` | Returns the same three fields as `Request()` once the worker finishes. |
| `Release(Handle): Boolean` | Waits if necessary and frees the handle. It is cleanup, not cancellation. Returns `false` for an invalid handle. |
| `Verify(Enabled): Boolean` | Sets the process-wide TLS certificate verification flag. See [TLS verification](tls.md#verify-the-remote-peer). |

Pass one `Name: Value` header per array entry. `Body` is text encoded as UTF-8 before transmission. For example, send JSON with `Content-Type: application/json` and use `Accept` to describe which response format you want.

### Read the result

| Index | Contents |
|---|---|
| `0` | HTTP status as text, such as `'200'` or `'404'`. `'-1'` indicates a request failure rather than a status from a server. |
| `1` | Response body as text. For `'-1'`, this slot contains the failure message when one is available. |
| `2` | A status line followed by response headers as one string. This is not a map or an array of headers. |

An HTTP error status such as `404` still means a server sent a response. It differs from connection, URL, and TLS errors, which are reported as `-1`.

### Example: send an HTTPS GET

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

The result depends on network access, the remote server, and the platform's TLS backend. An accepted request typically reports `HTTP status: 200`. The example does not bypass certificate verification on failure.

## Run a request in the background

Call `IsDone()` before calling `Response()`. Before completion, or with an invalid handle, `Response()` returns `['-1', '', '']`. Process the result before calling `Release()` in a `finally` block. In a polling loop, wait briefly between checks rather than spinning. In a GUI application, have the GUI loop check for completion instead of blocking the event thread in `Release()`.

## Redirects

The client follows redirects with `Location` for statuses `301`, `302`, `303`, `307`, and `308`, up to ten hops. At the limit, it returns the last redirect response rather than following another hop.

| Status | Effect on the request |
|---|---|
| `301`, `302` | A `POST` becomes `GET` and its body is dropped. |
| `303` | Any method other than `HEAD` becomes `GET` and its body is dropped. |
| `307`, `308` | The method and body are retained. |

When the host or port changes, the client removes `Authorization`, `Cookie`, and `Host` from the supplied headers. This is not a general filter for sensitive data. The API does not expose a redirect policy or guarantee that a redirect stays on HTTPS. Avoid sending secrets to endpoints whose redirect behavior you do not control.

To receive rather than send requests, see the [Loopback HTTP and HTTPS Server](http-server.md).