---
description: Use Core.Json.Document when you need to parse a document once, navigate its structure, and make several changes.
icon: material/code-json
tags:
    - Standard Library
    - Core Library
    - Data
---

# JSON

Use `Core.Json.Document` when you need to parse a document once, navigate its structure, and make several changes. `Document.Parse(Text)` returns a document, `Root` exposes its first node, `Clone()` makes an independent document, and `ToJson()` serializes it. For quick one-off lookups on JSON text, use the [text-oriented functions](#text-oriented-functions).

## Choose an API

| Need | Use |
|---|---|
| Check whether text is valid JSON | `IsValid(Text)` |
| Walk or update multiple members | Parse a `Document` once and work with nodes. |
| Read or change one value in JSON text | `Read(Json, Path)` and `Write(Json, Path, Value)`. See [text-oriented functions](#text-oriented-functions). |
| Edit without changing the original | `Document.Clone()` before calling node setters. |
| Embed a string in JSON text | `Quote(Text)` for a JSON string literal, including the surrounding quotes. |

## `Document` component

### `Document.Parse(Text: String): Document`

Parse a JSON string and return a document that owns the parsed value. `Text` is JSON content, not a file path. Invalid JSON raises rather than returning an empty document. Use `IsValid(Text)` when you only need a Boolean check.

### `Document.Root: Node`

Read-only property for the document's root value. It can represent a scalar, an object, an array, or JSON null. The property cannot be assigned directly. To change the root value, call a setter on the returned node.

### `Document.Clone(): Document`

Return an independent copy of the complete document. Edits through nodes obtained from the copy do not affect the original. Obtain those nodes from the clone rather than reusing nodes from the original.

### `Document.ToJson(): String`

Serialize the document's current value as JSON text. This reflects edits made through its nodes. It is not a copy of the input text and should not be used to recover its original spacing.

## `Node` component

A node identifies a location in a document, not a detached copy of its value. After inserting, removing, or replacing container contents, obtain fresh child nodes as needed. For example, removing array element `0` shifts other indexes, and a node reference saved for index `1` still represents index `1`.

### `Node[Key]` and `Node[Index]`

Index objects with an exact `String` key and arrays with a zero-based integer index. A missing key, negative or out-of-range index, or the wrong container kind raises. Test `Contains(Key)` or compare the index with `Count` before accessing optional values. A key containing `.` is treated literally.

### `Node.Kind: JsonKind`

Read-only enum identifying the JSON kind. The enum declares `Unknown`, `Number`, `String`, `Boolean`, `Null`, `Array`, and `Object`. A present member of kind `Null` is not a missing member. Integer and floating-point values both have kind `Number`.

### `Node.Count: LongInteger`

Return the number of array elements or object members. Reading `Count` on a scalar raises.

### `Node.Contains(Key: String): Boolean`

Return `true` when the object contains the exact key, even if its value is null. Calling it on a nonobject raises.

### `Node.Keys(): array of String`

Return the object's keys. Calling it on a nonobject raises. To traverse array values, use integer indexes from zero up to but not including `Count`.

### Scalar accessors

These methods read without changing the node. They raise for the wrong JSON kind rather than coerce text, numbers, and booleans.

| Method | Result and accepted input |
|---|---|
| `AsString(): String` | A JSON string as Topaz text. |
| `AsInteger(): LongInteger` | A JSON number representable as a signed 64-bit integer and readable in integer form. This does not round fractional numbers. |
| `AsFloat(): Double` | A JSON number as a double-precision value. |
| `AsBoolean(): Boolean` | A JSON Boolean. |

### Scalar setters

Each setter replaces the value at the node's location and returns no value. Replacing a container also replaces its contents.

| Method | Replacement |
|---|---|
| `SetString(Value: String)` | A JSON string. |
| `SetInteger(Value: LongInteger)` | A JSON number stored as a signed integer. |
| `SetFloat(Value: Double)` | A JSON number. Nonfinite values raise. |
| `SetBoolean(Value: Boolean)` | A JSON Boolean. |
| `SetNull()` | JSON null. The member still exists. |

### `Node.Add(Value: Node)` and `Node.Add(Key: String, Value: Node)`

Append a copy of `Value` to an array or insert a copy at a new object key. The key overload raises if the key already exists. The overload without a key requires an array. Neither form links the destination to the original node.

### `Node.Remove(KeyOrIndex)`

Delete the exact key from an object or the zero-based index from an array. A missing key, invalid index, or wrong container kind raises. Use `SetNull()` instead if the member must remain present with an explicit null value.

## Example: distinguish a missing key from null

```topaz
use Core.Json(Document, JsonKind);

var Config := Document.Parse('{"service.port":8080,"label":null}');
if Config.Root.Contains('service.port') then begin
  var Port := Config.Root['service.port'];
  Port.SetInteger(9090);
  PrintLine(Port.AsInteger());
end;
PrintLine(Config.Root.Contains('missing'));
PrintLine(Config.Root.Contains('label'));
PrintLine(Config.Root['label'].Kind = JsonKind.Null);
```

The output is `9090`, `false`, `true`, and `true`. The period in `'service.port'` is part of the key. `label` is present and null, while `missing` is absent.

## Text-oriented functions

For one-off lookups you can skip the `Document` component and work directly on JSON text. Each function parses its `Json` argument again, so prefer a `Document` when you read or change many values.

These functions are lenient. They never raise for malformed JSON or a missing location. Instead they return an empty string, `-1`, an empty array, or the original text, as shown in the table. Use `IsValid` first when you must distinguish bad input from an absent value.

| Function | Result |
|---|---|
| `IsValid(Json): Boolean` | `true` when the text parses as JSON. Empty or whitespace-only text is invalid. |
| `Read(Json, Path): String` | The value at `Path` as text. Strings are returned without quotes, `true`, `false`, and `null` as words, numbers as written, and objects and arrays as compact JSON. An empty path returns the root. A missing location or invalid JSON returns `''`. |
| `Kind(Json, Path): String` | `'object'`, `'array'`, `'string'`, `'number'`, `'boolean'`, or `'null'`. A missing location returns `''`. |
| `Count(Json, Path): LongInteger` | The number of members of an object or elements of an array. Returns `-1` for scalars and missing locations. |
| `Keys(Json, Path): array of String` | An object's keys in document order, or an empty array. |
| `Item(Json, Path, Index): String` | The member or element at a zero-based `Index`, formatted like `Read`. An out-of-range index returns `''`. |
| `Write(Json, Path, Value): String` | Returns new JSON text with `Value` stored at `Path`. See the rules below. |
| `Remove(Json, Path): String` | Returns new JSON text without that object key or array element. A missing location leaves the content unchanged. Invalid input is returned as it was passed. |
| `Format(Json, Indent): String` | Pretty-prints with `Indent` spaces per level. An `Indent` of `0` or less returns compact JSON. Invalid input is returned unchanged. |
| `Quote(Text): String` | A JSON string literal for `Text`, including the surrounding quotes and escapes. |

A **path** is a sequence of object keys separated by dots, with `[n]` for a zero-based array index, such as `limits.depth` or `tags[1]`. Unlike `Node[Key]`, text paths cannot address a key that contains `.` or `[`.

`Write` parses `Value` as JSON first, so `'4'` stores a number and `'{"a":1}'` stores an object. Text that is not valid JSON is stored as a string. Missing intermediate objects are created, an array index beyond the end pads the array with `null`, and an existing key is replaced. Invalid `Json` starts from an empty object. If an intermediate location is a scalar, the content is returned without that change. Output from `Write`, `Remove`, and `Format` with `Indent <= 0` is compact JSON in the form `{ "a" : 1 }`. Do not compare it to the input text.

```topaz
use Core.Json(Read, Count, Write, Quote);

var Text := '{"name":"Topaz","tags":["fast","small"],"limits":{"depth":3}}';
PrintLine(Read(Text, 'tags[1]'));
PrintLine(Count(Text, 'tags'));
PrintLine(Write('{}', 'a.b', '"x"'));
PrintLine(Quote('say "hi"'));
```

```text
small
2
{ "a" : { "b" : "x" } }
"say \"hi\""
```

Use `Quote` for a JSON string literal rather than inserting unescaped input into JSON text.

## Edit a copy

```topaz
use Core.Json(Document);

var Original := Document.Parse('{"retries":2}');
var Draft := Original.Clone();
Draft.Root['retries'].SetInteger(4);
PrintLine(Original.Root['retries'].AsInteger());
PrintLine(Draft.Root['retries'].AsInteger());
```

The output is `2` and `4`. Copying a node variable is not the documented way to make an independent editing surface. Clone the document, then get the node from the clone.
