---
tags:
    - Standard Library
    - Core Library
---

# JSON

Use `Core.Json.Document` when you need to parse a document once, navigate its structure, and make several changes. `Document.Parse(Text)` returns a document, `Root` exposes its first node, `Clone()` makes an independent document, and `ToJson()` serializes it.

## Choose an API

| Need | Use |
|---|---|
| Check whether text is valid JSON | `IsValid(Text)` |
| Walk or update multiple members | Parse a `Document` once and work with nodes. |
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

The module also provides text-oriented utilities: `IsValid`, `Read`, `Kind`, `Count`, `Keys`, `Item`, `Quote`, `Write`, `Remove`, and `Format`. Use `Quote` for a JSON string literal rather than inserting unescaped input into JSON text.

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
