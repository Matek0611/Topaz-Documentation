---
tags:
    - Standard Library
    - Core Library
    - Networking
---

# Local HTTP Server

`Core.HTTP` serves local tools that need an HTTP endpoint. A peer-address check admits only `127.0.0.1`. That check does not mean the socket binds exclusively to the loopback interface. Use [Core.Net](socket.md) for outbound requests. The server does not provide TLS and is not a public web deployment API.

| Function | Behavior |
|---|---|
| `Listen(Port, Root)` | Starts the server worker and returns a handle. Pass an empty root to handle requests in Topaz rather than serving static files. |
| `Next(Handle)` | Returns `[id, method, path, query, body]` as strings. An empty array means no request was dequeued. |
| `Respond(Handle, Id, Status, ContentType, Body)` | Replies to a pending request and reports whether it was still available. Convert the request ID with `LongInteger(Request[0])`. |
| `Stop(Handle)` | Stops the worker and releases the handle. |

## Route a request

Test routing separately from the listener by passing a request array with the same layout as `Next`. This example handles a health check and returns `404` for an unknown path.

```topaz
function RouteStatus(Request: array of String): Integer;
  if (Request[1] = 'GET') and (Request[2] = '/health') then
    exit 200;
  exit 404;
end;

PrintLine(RouteStatus(['1', 'GET', '/health', '', '']));
PrintLine(RouteStatus(['2', 'GET', '/missing', '', '']));
```

The output is `200` and `404`. In a server loop, pass only a nonempty result from `Next` to the router. Use the returned status and a matching body in `Respond`. When there is no request, pause briefly before polling again. If the server gets no response within ten seconds, the client receives HTTP `504`. Call `Stop` in `finally` to release the listener. A server handle is not a readiness check because binding happens on the worker.

For static assets, supply a directory containing only files you intend to serve. A matching file can be returned before a request reaches your handler.
