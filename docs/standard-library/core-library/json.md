---
tags:
    - Standard Library
    - Core Library
---

# JSON

Use `Core.Json.Document` when you need to parse a document once, navigate its structure, and make several changes. `Document.Parse(Text)` returns a document, `Root` exposes its first node, `Clone()` makes an independent document, and `ToJson()` serializes it.

| Node operation | Behavior |
|---|---|
| `Node['key']`, `Node[Index]` | Access an exact object key or a zero-based array element. |
| `Contains(Key)`, `Keys()` | Inspect object keys before accessing optional members. |
| `Kind` | Distinguishes JSON kinds, including `JsonKind.Null`. |
| `AsString()`, `AsInteger()`, `AsFloat()`, `AsBoolean()` | Read a scalar value. |
| `SetString`, `SetInteger`, `SetFloat`, `SetBoolean`, `SetNull` | Update a node in the document. |
| `Add`, `Remove` | Edit object or array membership. |

```topaz
use Core.Json(Document, JsonKind);

var Config := Document.Parse('{"service.port":8080,"label":null}');
if Config.Root.Contains('service.port') then begin
  var Port := Config.Root['service.port'];
  Port.SetInteger(9090);
  PrintLine(Port.AsInteger());
end;
PrintLine(Config.Root['label'].Kind = JsonKind.Null);
```

The output is `9090` and `true`. The period in `'service.port'` is part of the key, not a path separator. A JSON null is distinct from a missing key and an empty string. Node mutations affect the owning document. Clone the document before editing if you need to keep the original.

The module also provides text-oriented utilities: `IsValid`, `Read`, `Kind`, `Count`, `Keys`, `Item`, `Quote`, `Write`, `Remove`, and `Format`. Use `Quote` for a JSON string literal rather than inserting unescaped input into JSON text.
