---
icon: material/file-import-outline
tags:
    - Standard Library
---

# Extending and embedding

Topaz supports two directions of native integration. A script can declare a function provided by a native shared library. A native application can also host a Topaz interpreter through the `tpzlib` C ABI.

## Call a native library

Apply `@External` to a function prototype and supply the library and exported symbol. Match the native parameter types, return type, and calling convention. A prototype has no Topaz body. Use the platform bindings and `StdC.Types` aliases rather than assuming that C types have the same width on every host.

```topaz
use StdC.Types(CLong);

|if def(WINDOWS)|
@External('msvcrt.dll', Name := 'labs')
function AbsoluteLong(Value: CLong): CLong;

PrintLine(AbsoluteLong(-42));
|end|
```

On Windows the example prints `42`. It requires the bundled `StdC` package. Loading a module does not prove its native symbols are present because the loader resolves them when called.

## Host the interpreter

Build or install the interpreter shared library with its matching `topaz.h`. Use `TopazCreateInterpreter` to create a handle. Set the packages path with `TopazSetPackagesPath` if scripts need additional packages. Run a file with `TopazRunFile` or named source text with `TopazRunCode`. Inspect a failure with `TopazGetLastError` and read the script exit code with `TopazGetExitCode`. Release the handle with `TopazFreeInterpreter` after execution ends.

Use the input, output, error, and hint callback types declared by the header with `TopazSetInterpreterEvent`. Keep callback context valid for as long as the interpreter can call it. Pass strings in the header's `tpzchar` representation. This is a 16-bit code unit on the documented hosts, not a Unix `wchar_t`.

:::compatibility
{
  "Windows": [{"feature": "C ABI in source", "support": "full", "version": "TPZCALL / __stdcall"}],
  "macOS": [{"feature": "C ABI in source", "support": "full", "version": "Default C convention"}],
  "Linux": [{"feature": "C ABI in source", "support": "full", "version": "Default C convention"}]
}
:::

The table describes the header's ABI branches. It does not imply that a prebuilt shared library is shipped for every host.