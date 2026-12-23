---
description: The bundled REST package builds local HTTP and HTTPS APIs on top of Core.HTTP.
icon: material/api
tags:
    - Standard Library
    - Networking
---

# REST

The bundled `REST` package builds local HTTP and HTTPS APIs on top of [`Core.HTTP`](../core-library/networking-and-security/http-server.md). Declare routes with attributes, register functions or controller instances, and return a `RestResult`. `REST` ships as a [preinstalled package](index.md), not as a `Core` module. Use a package directory and interpreter from the same distribution.

| Module | Import it for |
|---|---|
| `REST.Attributes` | Route and controller declarations. |
| `REST.Router` | Handler registration and direct route lookup. |
| `REST.Context` | The request object passed to each handler. |
| `REST.Results` | Explicit responses, response headers, and helpers for common status codes. |
| `REST.Json` | Serialize a value to JSON independently of a response. |
| `REST.Server` | Socketless dispatch, the live request loop, and listener lifecycle. |
| `REST.Health` | Optional `GET /health` liveness endpoint. |
| `REST.Meta` | Optional `GET /meta/routes` route listing. |

## Test a route without opening a socket

This example registers a city lookup and dispatches two requests directly. `Handle()` takes the method, path, raw query, body, and raw headers as separate strings. It returns a `RestResult`, even when no route matches.

```topaz
use REST.Attributes(HttpGet);
use REST.Context(RestContext);
use REST.Results(RestResult, PlainText);
use REST.Router(AddFunction);
use REST.Server(Handle);

@HttpGet('/cities/{id:int}')
function ShowCity(Request: RestContext): RestResult;
  Result := PlainText(200, 'Siedlce #' + Request.Param('id'));
end;

AddFunction(ShowCity);

var Reply := Handle('GET', '/cities/7', '', '', '');
PrintLine(Reply.Status);
PrintLine(Reply.Body);
PrintLine(Handle('GET', '/cities/Lublin', '', '', '').Status);
```

```text
200
Siedlce #7
404
```

Use `Handle()` to test routing, request parsing, and result construction. It does not exercise listener behavior, TLS, or live handler timeouts.

## Declare and register routes

| Declaration or function | Behavior |
|---|---|
| `@Route(Path, Verb := 'GET', Timeout := 0)` | Maps a function or method to a path and HTTP verb. Repeat this attribute to register multiple routes on the same handler. |
| `@HttpGet(Path)`, `@HttpPost(Path)`, `@HttpPut(Path)`, `@HttpPatch(Path)`, `@HttpDelete(Path)` | Map a handler to the named verb. Each also accepts a `Timeout` in milliseconds. |
| `@Controller(Prefix)` | Declares a shared prefix on a component type. For example, prefix `/cities` and method path `/{id:int}` combine into `/cities/{id:int}`. |
| `REST.Router.AddFunction(Handler): Integer` | Registers the function's route attributes and returns the number of routes added. |
| `REST.Router.AddFunctions(Handlers): Integer` | Registers an array of function values in order and returns the total number of routes added. Use this for multiple handlers declared in the main script. |
| `REST.Router.AddController(Instance): Integer` | Registers attributed public methods on the supplied component instance and returns the number of routes added. |
| `REST.Router.AddModule(ModuleName): Integer` | Discovers route-attributed functions and `@Controller` types in an imported module. Returns the number of routes actually added. |
| `REST.Router.Count(): Integer`, `Clear()` | Read the package's route count or remove all routes. Register routes before serving requests. |
| `REST.Router.Describe(): array of String` | Returns one `VERB pattern` string per route, in registration order. This lists patterns, not URLs with parameters filled in. |

Handlers receive one `RestContext`. Return a `RestResult` to control the response. A returned value of another type is serialized as a `200` JSON response.

Literal path segments are case-sensitive and take precedence over captures when comparing otherwise matching routes. `{name}` captures one nonempty segment. `{name:int}` accepts digits only, not a leading sign, and still returns a string from `Param()`. Convert and check its numeric range separately if needed. If two routes have the same specificity, the first registered match wins.

An unknown path produces `404`. A path that matches only other verbs produces `405` with an `Allow` header. `HEAD` can match a `GET` route. If there is no explicit matching `OPTIONS` handler but other verbs match the path, the package returns `204` with `Allow`.

### Choose explicit registration or module discovery

Use `AddFunctions([FirstHandler, SecondHandler])` for a known group of functions. The result counts routes, not functions. A function without a route attribute adds no routes, while a function with repeated `@Route` attributes can add several.

Use `AddModule('Package.Module')` when the route declarations live in a separate module. Import it with `use` first, then pass its dotted module name as text. Discovery registers eligible functions and creates an instance of each discovered `@Controller` component using its no-argument constructor. Use `AddController(Instance)` instead when the component requires constructor arguments or must be configured before serving.

An unknown module raises. Overloaded functions are skipped, and a member that fails discovery or construction can be skipped without preventing other routes from registering. Check the returned count or inspect `Describe()` when particular routes must be present. Registration appends to the shared table. Calling `AddModule()` again is not a refresh or a deduplication step.

### Example: opt in to health and route information

`REST.Health` and `REST.Meta` do not register themselves on import. The first supplies a function route and the second supplies a controller route, so the example also shows both discovery paths. Run it as a standalone script to start with an empty route table.

```topaz
use REST.Health(Check);
use REST.Meta(MetaRoutes);
use REST.Router(AddModule);
use REST.Server(Handle);

PrintLine(AddModule('REST.Health'));
PrintLine(AddModule('REST.Meta'));

var HealthReply := Handle('GET', '/health', '', '', '');
PrintLine(HealthReply.Status);
PrintLine(HealthReply.Body);

var RouteReply := Handle('GET', '/meta/routes', '', '', '');
PrintLine(RouteReply.Status);
PrintLine(RouteReply.Body);
```

```text
1
1
200
{"status":"ok"}
200
["GET /health","GET /meta/routes"]
```

`GET /health` is a liveness check only. It does not check dependencies or establish readiness. `GET /meta/routes` returns the current route list as a JSON array, including itself. It exposes route patterns, not a generated API schema. Register it only where callers should be able to inspect those patterns.

### Inspect a match before dispatch

`REST.Router.Lookup(Verb, Path): RouteMatch` runs the matcher without invoking a handler. The result has these fields:

| Field | Meaning |
|---|---|
| `Status` | `200` means a handler matched, not that the handler will return `200`. Otherwise the lookup reports `404` or `405`. Automatic `OPTIONS` responses are produced during dispatch, not lookup. |
| `Index` | Index of the selected entry in the route table, or `-1` if no handler matched. |
| `Allow` | Comma-separated verbs from matching path patterns, in registration order. Multiple patterns can contribute the same verb. |
| `ParamNames`, `ParamValues` | Parallel arrays for the captures from the selected route. |

The router compares slash-separated segments without normalizing them. `/cities/7/` has a trailing empty segment and does not match `/cities/{id:int}`. Controller prefixes concatenate with method paths, so prefer a prefix without a trailing slash and a method path with a leading slash. Pass the path and query separately to `Handle()`. To simulate a live request, pass the already decoded path and the still-encoded query.

## Read request data

`REST.Context.RestContext` exposes `Verb`, `Path`, `RawQuery`, `Body`, and `RawHeaders`. Its lookup methods operate on the captured parameters, parsed query string, or raw request text.

| Member | Contract |
|---|---|
| `Param(Name): String` | Looks up a path capture without regard to case. Returns `''` when absent. |
| `Query(Name, Default): String` | Looks up a URL-decoded, case-sensitive query key. Returns `Default` if absent. A present key without a value returns `''`. |
| `Header(Name): String` | Finds a header without regard to case and trims its value. Returns `''` when absent. |
| `JsonValue(Path): String` | Reads a value at a [`Core.Json.Read()` path](../core-library/data-and-collections/json.md) as text. Use a parsed JSON document when you need to inspect value types or validate the request body. |

If a lookup matches a name more than once, the last matching entry wins. Validate request data in the handler. A route constraint only determines whether a path matches.

### Example: read and respond to a JSON POST in a controller

This controller returns `400` when `city` has no usable text value. Otherwise it echoes the city as JSON, returns `201`, and sets a `Location` header. The example does not persist data. A real creation handler would use the identifier of the newly stored resource.

```topaz
use REST.Attributes(Controller, HttpPost);
use REST.Context(RestContext);
use REST.Results(RestResult, BadRequest, Created);
use REST.Router(AddController);
use REST.Server(Handle);

@Controller('/trips')
type TripRoutes = component
  @HttpPost('/requests')
  public method RequestTrip(Request: RestContext): RestResult;
    var City := Request.JsonValue('city');
    if City = '' then
      Result := BadRequest('Supply a destination city.')
    else
      Result := Created(#['city': City], '/trips/requests/7');
  end;
end;

var Routes: TripRoutes := TripRoutes();
PrintLine(AddController(Routes));

var Reply := Handle('POST', '/trips/requests', '', '{"city":"Lublin"}',
  'Content-Type: application/json');
PrintLine(Reply.Status);
PrintLine(Reply.Headers[0]);
PrintLine(Reply.Body);
PrintLine(Handle('POST', '/trips/requests', '', '{}', '').Status);
```

```text
1
201
Location: /trips/requests/7
{"city":"Lublin"}
400
```

`JsonValue()` is a convenience accessor, not a schema check. For an endpoint that must reject non-string values, malformed input, or unexpected fields, parse the request with [`Core.Json.Document`](../core-library/data-and-collections/json.md#document-component) and validate the resulting nodes explicitly.

## Build a response

`REST.Results.RestResult.New(Status, Body, ContentType)` creates a response with an empty `Headers` array. Read or set its `Status`, `Body`, and `ContentType` fields directly. `AddHeader(Name, Value)` appends a header and returns the same result for chaining.

| Helper | Response |
|---|---|
| `Ok(Value)` | `200` with a JSON body. |
| `Created(Value, Location)` | `201` with a JSON body. A nonempty `Location` adds a response header. |
| `NoContent()` | `204` without a body. |
| `JsonResult(Status, Value)` | The specified status with a JSON body. |
| `PlainText(Status, Text)` | The specified status with a UTF-8 plain-text body. |
| `Problem(Status, Title, Detail)` | A problem JSON body with `title`, `status`, and `detail` fields. |
| `BadRequest(Detail)`, `NotFound(Detail)` | Problem responses with status `400` or `404`. |

`REST.Json.ToJson(Value)` serializes strings, numbers, Booleans, `nil`, arrays, maps, and component properties. Component serialization reads properties through reflection. Construct an explicit response map when only selected fields should be exposed. A handler exception produces a generic `500` problem response rather than including the exception text in the body.

`Ok()` and `Created()` serialize their input. Passing an already serialized JSON string produces a JSON **string**, not an object. If you already have JSON text, construct a `RestResult` with that body and the appropriate content type. Map keys are converted to strings. Do not rely on JSON object member order, and avoid passing object graphs that refer back to themselves.

## Serve requests and manage shutdown

For a live service, register handlers as above, then call `Start(Port)` or `StartTls(Port, CertFile, KeyFile, Password)`. Both return `false` if startup fails. On success, call `Run()` to enter the request loop or call `Poll(WaitMs)` from your own loop. The listener binds to IPv4 loopback. `StartTls()` uses the same [TLS backends and credential formats](../core-library/networking-and-security/tls.md#server-credentials) as `Core.HTTP.ListenTls()`.

| `REST.Server` member | Behavior |
|---|---|
| `Run()` | Runs the request loop until stopped. |
| `Poll(WaitMs): Integer` | Processes at most one new request and checks outstanding asynchronous replies. Returns the number of requests still in flight, not the number served. |
| `Halt()` | Makes `Run()` return without closing the listener. |
| `Shutdown(GraceMs)` | Polls for outstanding asynchronous handlers during the grace period, replies `503` to those still pending, and closes the listener. It does not cancel handler tasks. |
| `SetDefaultTimeout(Milliseconds)` | Sets the package-level asynchronous timeout. The default is `30000`. A route timeout of `0` uses the default. A default of `0` disables the package-level deadline, not the underlying HTTP listener timeout. |

Ordinary handlers run inline, so keep them short. An `@Async` handler can return `RestResult` from the task pool while the server loop continues handling requests. In live mode the polling loop can send `504` when an asynchronous handler exceeds its deadline. A late reply is discarded rather than cancelling the task. In socketless mode, `Handle()` waits for the task instead.

### Try the city lookup in a terminal

In the first example, import `Start`, `Run`, and `Shutdown` from `REST.Server` instead of `Handle`. Keep the handler and `AddFunction(ShowCity)`. Replace the test calls below registration with:

```topaz
if not Start(8080) then
  PrintLine('Could not start the REST listener on port 8080.')
else begin
  try
    Run();
  finally
    Shutdown(1000);
  end;
end;
```

While the server is running, issue this request from a separate terminal:

```console
curl -i http://127.0.0.1:8080/cities/7
```

Expect HTTP `200`, `Content-Type: text/plain` with a UTF-8 charset, and body `Siedlce #7`. To control shutdown from an application, call `Halt()` so `Run()` returns through `finally`, or use your own polling loop with an explicit stop condition. Do not assume forcibly terminating the process runs `finally`. The package manages one listener per loaded module, so call `Shutdown()` before starting it again.

### Understand request deadlines

- **Synchronous handler:** Runs inside `Poll()`. The package does not interrupt it when the route timeout elapses.
- **Asynchronous handler:** The polling loop checks outstanding tasks and their deadlines. The timeout is not a hard execution limit. Continuing tasks can still perform side effects after a timeout response. Avoid sharing mutable controller state across concurrent handlers without coordination.
- **Shutdown:** `Halt()` only stops the loop. The shutdown grace period is a chance to send outstanding replies before closing the listener, not a guarantee that every task has finished or every reply was delivered.

### Platform compatibility

The package uses the interpreter's HTTP and TLS backends. HTTPS still binds to IPv4 loopback, and clients need to trust the server certificate.

:::compatibility
{
  "Windows": [
    {"feature": "HTTPS listener", "support": "full", "version": "Uses Schannel. See the TLS reference for PEM and PKCS #12 credential requirements."}
  ],
  "macOS": [
    {"feature": "HTTPS listener", "support": "full", "version": "Requires the OpenSSL runtime and uses PEM credentials."}
  ],
  "Linux": [
    {"feature": "HTTPS listener", "support": "full", "version": "Requires the OpenSSL runtime and uses PEM credentials."}
  ]
}
:::
