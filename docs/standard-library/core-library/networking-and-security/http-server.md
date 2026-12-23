---
description: Core.HTTP serves local tools that need an HTTP or HTTPS endpoint.
tags:
    - Standard Library
    - Core Library
    - Networking
---

# Loopback HTTP and HTTPS Server

`Core.HTTP` serves local tools that need an HTTP or HTTPS endpoint. The current listener binds to the IPv4 loopback address `127.0.0.1` and also checks the peer address. It is not a public web deployment API. Use [Core.Net](http-client.md) to make outbound requests.

For attribute routing, request contexts, and JSON response helpers, use the bundled [REST package](../../preinstalled-packages/rest.md).

## Listener and response functions

| Function | Behavior |
|---|---|
| `Listen(Port, Root): Integer` | Starts a plain HTTP listener. Returns a nonnegative handle when ready, or `-1` if startup fails. Supply an unused port from `1` to `65535`. |
| `ListenTls(Port, Root, CertFile, KeyFile, KeyPassword): Integer` | Starts an HTTPS listener using the same request API. See [server credentials](tls.md#server-credentials) for supported formats and self-signed local testing. |
| `Next(Handle): array of String` | Dequeues one request. Returns an empty array when none is available or the handle is invalid. |
| `Respond(Handle, Id, Status, ContentType, Body): Boolean` | Replies to a pending request with one content type. Convert the request ID with `LongInteger(Request[0])`. |
| `RespondEx(Handle, Id, Status, Headers, Body): Boolean` | Replies with an array of `Name: Value` headers. Include `Content-Type` in the array when the body has a specific media type. |
| `Stop(Handle): Boolean` | Stops the listener and releases the handle. Use it in `finally` after successful startup. |

For either response method, `false` means the request was not available, for example because it had already timed out. A successful response call hands the result to the server worker. It is not a delivery acknowledgment from the client.

## Read a queued request

| Index | Contents |
|---|---|
| `0` | Request ID as text. Use it with the handle of the listener that returned it. |
| `1` | Method, such as `GET` or `POST`. |
| `2` | Decoded URL path without the query. For example, `/hello%20world?x=1` gives `/hello world`. |
| `3` | Raw query string without `?`. Topaz does not parse it into parameters. |
| `4` | Body decoded as text. |
| `5` | Request headers as one newline-separated string. |

## Route a request

Test routing separately from the listener by passing a request array with the same layout as `Next`. This example handles a health check and returns `404` for an unknown path.

```topaz
function RouteStatus(Request: array of String): Integer;
  if (Request[1] = 'GET') and (Request[2] = '/health') then
    exit 200;
  exit 404;
end;

PrintLine(RouteStatus(['1', 'GET', '/health', '', '', '']));
PrintLine(RouteStatus(['2', 'GET', '/missing', '', '', '']));
```

The output is `200` and `404`. In a server loop, pass only a nonempty result from `Next()` to the router. Use the returned status and a matching body in `Respond()`. When there is no request, pause briefly before polling again. If no handler answers within 30 seconds, the server prepares an HTTP `504` response. A client with a shorter timeout may stop waiting first.

### Example: serve one request

```topaz
use Core.HTTP(Listen, Next, RespondEx, Stop);

var Server := Listen(8080, '');
if Server < 0 then
  PrintLine('Could not start the loopback listener on port 8080.')
else begin
  try
    PrintLine('Waiting for one request on port 8080.');
    var Replied := false;
    for var Attempt := 1..3000 do begin
      var Incoming := Next(Server);
      if Incoming.Size() > 0 then begin
        Replied := RespondEx(Server, LongInteger(Incoming[0]), 200,
          ['Content-Type: text/plain; charset=utf-8'], 'Łuków is ready.');
        break;
      end;
      System.Sleep(10);
    end;
    if Replied then begin
      PrintLine('After the client receives the response, press Enter to stop.');
      ScanLine();
    end
    else PrintLine('No response was queued.');
  finally
    Stop(Server);
  end;
end;
```

In another terminal, run `curl http://127.0.0.1:8080/` while the script is waiting. The first request returns `200` with `Łuków is ready.`. Wait for the client to display the response before pressing Enter in the server terminal. Stopping the listener earlier can close an active connection before it finishes writing the response.

For HTTPS, use `ListenTls()` with [server credentials](tls.md#server-credentials) and change the client URL to `https://`. Use a client that trusts the example server's certificate and a URL that matches the certificate identity.

## Serve static files or handle requests in Topaz

Pass `''` as `Root` to route all requests in Topaz. With a nonempty root, matching files for `GET` and `HEAD` can be served before the request reaches your handler. A directory URL ending in `/` looks for `index.html`. Use a directory reserved for public assets, not a project directory that also holds private configuration or TLS keys.

HTTPS protects the connection. It does not authenticate users or make requests from other local programs trustworthy. Validate request methods, paths, and content even on a loopback listener.
