---
description: Native addresses, the nil literal and typed pointers.
icon: material/vector-point-select
tags:
    - Build-in Type
    - Language Reference
---

# Pointers

`Pointer` represents a native address. `nil` is the null pointer literal and can be compared for equality:

```topaz
var Ptr: Pointer := nil;
PrintLine(Ptr = nil);
```

`CString` and `CWideString` are distinct types for null-terminated native text. See [Strings](strings.md). A pointer is not the same as a `ref` argument. `ref` passes a Topaz variable by reference to a function.

## Handle a nullable native result

When a native API documents `nil` as an absent address, check for it before passing the result to another native call. The test does not establish that a non-null address remains valid.

```topaz
function DescribeAddress(Address: Pointer): String;
  if Address = nil then
    exit 'No native address';
  exit 'Native address supplied';
end;

PrintLine(DescribeAddress(nil));
```

This prints `No native address` without accessing memory. A pointer does not indicate whether the caller owns the underlying resource or may keep using it. Follow the API's ownership, release, and lifetime requirements. Do not construct an address by casting an arbitrary integer to `Pointer`.

## Create a function pointer

`FunctionType(Result, Args...)(Function)` turns a Topaz function into a native callback `Pointer` that C code can call. See [Pass a Topaz function to native code](../extending-and-embedding.md#pass-a-topaz-function-to-native-code).

## Syntax

```bnf
<Pointer Declaration> ::= "var" <Identifier> ":" "Pointer" [":=" <Expression>] ";"
<Nil Literal> ::= "nil"
```
