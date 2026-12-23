---
description: Call functions from native shared libraries, and run Topaz from another application.
icon: material/file-import-outline
tags:
    - Language Reference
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

## Pass a Topaz function to native code

Many C libraries take a function pointer, for example a comparer for `qsort`. `FunctionType(Result, Arg1, Arg2, ...)(Function)` wraps a Topaz function or anonymous function in a native callback and returns it as a `Pointer`.

- The first argument is the result type. Write `nil` for a function that returns nothing.
- The remaining arguments are the parameter types, in order.
- Use the native-compatible types: integers, `Single`, `Double` and `Pointer`.
- A parameter declared with `ref` is passed to native code by address. Name its type after the result, for example `FunctionType(nil, Double)(Scale)`.

```topaz
use StdC.StdLib(qsort, free);
use StdC.Memory(Alloc, ReadInt32, WriteInt32);

function Ascending(A: Pointer, B: Pointer): Integer;
  var X := ReadInt32(A);
  var Y := ReadInt32(B);
  Result := 0;
  if X < Y then Result := -1;
  if X > Y then Result := 1;
end;

var Items := Alloc(16);
try
  var Values: array of Integer := [30, -1, 20, 5];
  for var I := 0..3 do WriteInt32(Items, Values[I], I * 4);
  qsort(Items, LongNatural(4), LongNatural(4),
    FunctionType(Integer, Pointer, Pointer)(Ascending));
  for var I := 0..3 do PrintLine(ReadInt32(Items, I * 4));
finally
  free(Items);
end;
```

```text
-1
5
20
30
```

The C library calls `Ascending` for each comparison, and the array ends up sorted.

### Call a callback from Topaz

A callback that you keep in an untyped variable can also be called from Topaz. This is handy for testing it before you hand it to native code.

```topaz
function AddOne(Value: Integer): Integer;
  exit Value + 1;
end;

var Step := 10;
var Callback := FunctionType(Integer, Integer)(AddOne);
var Add := FunctionType(Integer, Integer)(^function(V: Integer): Integer; Result := V + Step; end);

PrintLine(Callback(41));
PrintLine(Add(5));
```

```text
42
15
```

Once you store the callback in a `Pointer` variable, a field or an array element, it is only an address. Native code can call it, but Topaz code cannot.

### Lifetime and threads

- **Lifetime:** a callback stays valid while anything refers to it, such as a variable, a record field, an array element or native code that stored the pointer. Topaz releases it after the last reference goes away. A callback that is only a temporary argument stays alive while native code runs it.
- **Closures:** an anonymous function keeps the variables it uses, as in the `Step` example above.
- **Threads:** native code may call a callback from another thread. The call re-enters the interpreter.
- **Errors:** raise no exception across the native boundary. Handle errors inside the callback and return a status.

See [StdC](../standard-library/preinstalled-packages/native-bindings/stdc/stdlib.md) for `qsort` and `bsearch`.

## Host the interpreter

Embedding runs Topaz inside your application process. It does not start the `topaz` command-line executable. Use a shared library and the `topaz.h` from the same interpreter source revision.

### Build the shared library

Install Lazarus with Free Pascal for the host's target architecture. From the root of the [Topaz Interpreter checkout](https://github.com/Matek0611/Topaz-Interpreter), register the required `TopazPkg` package and build the library project in its default mode:

=== "Windows PowerShell"

    ```powershell
    lazbuild --add-package-link .\package\topazpkg.lpk
    lazbuild .\interpreter\tpzlib\topaz.lib.lpi
    ```

=== "Linux"

    ```sh
    lazbuild --add-package-link package/topazpkg.lpk
    lazbuild interpreter/tpzlib/topaz.lib.lpi
    ```

=== "macOS"

    ```sh
    lazbuild --add-package-link package/topazpkg.lpk
    lazbuild --ws=cocoa interpreter/tpzlib/topaz.lib.lpi
    ```

Look in the `bin` folder of the Topaz folder for `topazlib.dll` on Windows, `libtopazlib.so` on Linux, or `libtopazlib.dylib` on macOS. The public header is `interpreter/tpzlib/topaz.h`. Match the host process architecture to the library architecture. An ARM64 process cannot load an x64 library directly.

### Use the C ABI from a host

1. Call `TopazCreateInterpreter(&handle)` and check its Boolean result. The handle is opaque. Do not dereference it.
2. Before running a program, use `TopazSetPackagesPath` if it imports preinstalled packages. Pass the directory that **contains** the package folders, such as the `packages` folder of the Topaz folder. Check the return value.
3. Optionally install callbacks with `TopazSetInterpreterEvent`. Use `TopazOutputCallback` for both output and error text. The callback receives a pointer and a length in UTF-16 code units. Copy the text before returning and do not assume the callback buffer is null-terminated. Keep callback functions and user data alive until execution finishes and the interpreter is freed or the callbacks are replaced.
4. Run named source text with `TopazRunCode` or a script file with `TopazRunFile`. If the call returns `false`, read `TopazGetExitCode` and `TopazGetLastError` before the next run. You can call `TopazGetLastError(handle, NULL, 0)` to get the message length, then allocate that many `tpzchar` elements plus one for the terminator. An explicit nonzero script exit can have an exit code but no message.
5. After execution has finished, call `TopazFreeInterpreter(&handle)` and check its result. Do not reuse the handle after freeing it.

C and C++ hosts can include `topaz.h` as the ABI declaration. Other languages should bind the same signatures through their foreign-function interface. Map `TopazHandle` to a pointer-sized value, `bool` to a one-byte Boolean, and `int64_t` to a signed 64-bit integer. String arguments are null-terminated UTF-16. On Linux and macOS, `tpzchar` is `uint16_t`, not the platform's `wchar_t`. Use `TPZCALL` for both exported functions and callbacks.

### Example: embed Topaz in a C# console application

Create a project with `dotnet new console -o TopazHost`, then replace its `Program.cs` with the following. The host takes the shared library path as its only argument.

```csharp
using System;
using System.IO;
using System.Runtime.InteropServices;

internal static class Program
{
    private const string Library = "topazlib";
    private const int OutputEvent = 1; // TOPAZ_EVENT_OUTPUT in topaz.h

    [UnmanagedFunctionPointer(CallingConvention.Winapi)]
    private delegate void OutputCallback(IntPtr userData, IntPtr text, int length);

    private static readonly OutputCallback OnOutput =
        (_, text, length) => Console.Write(Marshal.PtrToStringUni(text, length));

    [DllImport(Library, ExactSpelling = true, CallingConvention = CallingConvention.Winapi)]
    [return: MarshalAs(UnmanagedType.I1)]
    private static extern bool TopazCreateInterpreter(out IntPtr handle);

    [DllImport(Library, ExactSpelling = true, CallingConvention = CallingConvention.Winapi)]
    [return: MarshalAs(UnmanagedType.I1)]
    private static extern bool TopazFreeInterpreter(ref IntPtr handle);

    [DllImport(Library, ExactSpelling = true, CallingConvention = CallingConvention.Winapi)]
    private static extern void TopazSetInterpreterEvent(
        IntPtr handle, int kind, OutputCallback callback, IntPtr userData);

    [DllImport(Library, ExactSpelling = true, CallingConvention = CallingConvention.Winapi,
        CharSet = CharSet.Unicode)]
    [return: MarshalAs(UnmanagedType.I1)]
    private static extern bool TopazRunCode(IntPtr handle, string name, string code);

    [DllImport(Library, ExactSpelling = true, CallingConvention = CallingConvention.Winapi)]
    private static extern long TopazGetExitCode(IntPtr handle);

    [DllImport(Library, ExactSpelling = true, CallingConvention = CallingConvention.Winapi)]
    private static extern int TopazGetLastError(IntPtr handle, IntPtr buffer, int capacity);

    private static string ReadError(IntPtr handle)
    {
        int length = TopazGetLastError(handle, IntPtr.Zero, 0);
        if (length == 0) return "No error message";

        IntPtr buffer = Marshal.AllocHGlobal(checked((length + 1) * sizeof(char)));
        try
        {
            TopazGetLastError(handle, buffer, length + 1);
            return Marshal.PtrToStringUni(buffer, length)!;
        }
        finally
        {
            Marshal.FreeHGlobal(buffer);
        }
    }

    private static int Main(string[] args)
    {
        if (args.Length != 1)
        {
            Console.Error.WriteLine("Pass the path to the Topaz shared library.");
            return 2;
        }

        string path = Path.GetFullPath(args[0]);
        NativeLibrary.SetDllImportResolver(typeof(Program).Assembly, (name, _, _) =>
            name == Library ? NativeLibrary.Load(path) : IntPtr.Zero);

        if (!TopazCreateInterpreter(out IntPtr handle))
        {
            Console.Error.WriteLine("Could not create the Topaz interpreter.");
            return 1;
        }

        int result = 0;
        try
        {
            TopazSetInterpreterEvent(handle, OutputEvent, OnOutput, IntPtr.Zero);
            if (!TopazRunCode(handle, "embedded.tpz", "PrintLine('Hello from Topaz');"))
            {
                Console.Error.WriteLine($"Topaz exit {TopazGetExitCode(handle)}: {ReadError(handle)}");
                result = 1;
            }
        }
        finally
        {
            if (!TopazFreeInterpreter(ref handle))
            {
                Console.Error.WriteLine("Could not free the Topaz interpreter.");
                result = 1;
            }
        }

        return result;
    }
}
```

Run the host from the interpreter checkout if that is where you created the project:

=== "Windows PowerShell"

    ```powershell
    dotnet run --project .\TopazHost -- .\bin\topazlib.dll
    ```

=== "Linux"

    ```sh
    dotnet run --project ./TopazHost -- ./bin/libtopazlib.so
    ```

=== "macOS"

    ```sh
    dotnet run --project ./TopazHost -- ./bin/libtopazlib.dylib
    ```

The host prints `Hello from Topaz` through its output callback. The static delegate keeps the callback alive. The code uses .NET's platform calling convention and explicitly marshals Boolean returns as one byte. To check the error path, replace the Topaz source string with `var Count := ;`. The host should report a Topaz error, free the handle, and return a nonzero process exit code.

:::compatibility
{
  "Windows": [{"feature": "C ABI in source", "support": "full", "version": "TPZCALL / __stdcall"}],
  "macOS": [{"feature": "C ABI in source", "support": "full", "version": "Default C convention"}],
  "Linux": [{"feature": "C ABI in source", "support": "full", "version": "Default C convention"}]
}
:::

The table describes the header's ABI branches. It does not imply that a prebuilt shared library is shipped for every host.