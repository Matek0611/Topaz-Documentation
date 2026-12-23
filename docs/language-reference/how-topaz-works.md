---
description: When you run a .tpz script, the topaz executable parses the source and runs it in a virtual machine (VM).
icon: material/cog-outline
tags:
    - Language Reference
    - Runtime
---

# How Topaz Works

When you run a `.tpz` script, the `topaz` executable parses the source and runs it in a virtual machine (VM). The VM interprets Topaz bytecode and can use a just-in-time (JIT) compiler to run eligible functions and loops as CPU machine code. A single program can use both paths without a separate build step.

## From source to execution

1. **Read and parse the source.** The lexer recognizes tokens and processes [preprocessor directives](lexical-structure/preprocessor.md). The parser builds a structured representation of declarations, statements, and expressions. A source file that fails to parse does not start executing.
2. **Emit bytecode.** After parsing the file, Topaz emits and runs its top-level statements in order. A function declaration prepares the function for later calls instead of running its body immediately. An import can bring in a built-in `Core` module or load source from a local module or a [preinstalled package](../standard-library/preinstalled-packages/index.md).
3. **Run instructions in the VM.** Topaz bytecode uses virtual registers. They are storage slots managed by the VM, not the physical registers of an x64 or ARM64 processor. The VM handles calls, runtime type operations, and exceptions. A garbage collector manages Topaz objects, but you still need to follow the ownership rules for [native pointers](inbuilt-types/pointers.md) and external resources.

The distinction matters when diagnosing errors. A syntax error can stop the file before execution. An error discovered during emission or execution of a later statement does not undo statements that already ran.

## When Topaz generates CPU machine code

| Path | When it is used | What happens when it does not apply |
|---|---|---|
| Automatic function JIT | At optimization level `1` or above, Topaz checks eligible declarations and can generate a native entry point while emitting bytecode. It does not wait for a function to become hot. | The function retains its bytecode body. Calls that do not qualify for the native path can use that body. |
| Automatic loop JIT | At level `1` or above, Topaz can mark supported `while`, counted `for`, and `for ... in` loops as JIT candidates. It attempts native compilation when execution reaches an eligible loop and can reuse the result. | The normal loop bytecode remains in place. Unsupported loop bodies or runtime values can keep the loop on the VM path. |
| Explicit `@Native` | The attribute asks Topaz to compile a supported function to CPU machine code. It is not a request to compile the entire script. | If the compiler cannot lower the declaration to native code, it can emit a bytecode body instead. For example, a string-processing function can still run as bytecode. |

The native compiler lowers supported operations into an intermediate representation (IR), then emits instructions for the interpreter's CPU target. Numeric functions with typed parameters and straightforward control flow are good candidates. Do not assume that `@Native` guarantees native execution or that all operations available to the VM are available to the native compiler.

`@External` and `@Kernel` serve different purposes. [`@External`](extending-and-embedding.md#call-a-native-library) calls code that already exists in a native library. [`@Kernel`](../standard-library/core-library/math-and-computing/gpu.md#execute-a-kernel) uses the compute-kernel path, whose available backends depend on the platform and device. Neither is the automatic CPU JIT.

[Portable Assembly](assembly/index.md) is a further path: you write ARM64-style instructions, and eligible [`@Assembly` functions](assembly/performance.md) are translated straight to machine code on x86-64 and ARM64.

### Try a native function

Save this as `runtime-demo.tpz`:

```topaz
use Core.Reflection(GetFunctionCode);
use Core.Text(Find);

@Native
function Calculate(Value: Integer): Integer;
  Result := (Value + 2) * (Value - 2);
end;

PrintLine(Calculate(7));
PrintLine(Find(GetFunctionCode(Calculate), 'Topaz native IR:', 0) >= 0);
```

```sh
topaz runtime-demo.tpz
```

The first line prints `45` on either execution path. The second prints `true` when the explicitly annotated function has a native IR listing and `false` when it falls back to bytecode. The listing is an intermediate representation, not a CPU disassembly. Reflection on an ordinary function can show its bytecode even when the VM also has an automatic native entry point for it.

## Control optimization when diagnosing a script

```sh
topaz --optimization-level=0 runtime-demo.tpz
topaz --optimization-level=1 runtime-demo.tpz
```

Level `1` is the default. Level `0` disables the bytecode optimizer and automatic function and loop JIT. It does **not** disable explicit `@Native`, so the demonstration can still report native IR at level `0`. To compare the automatic paths, remove `@Native` and compare the calculation's output with the two settings. The CLI accepts levels `0` through `4`. Level `2` adds some bytecode cleanup, and higher values do not imply that more of the program will be compiled to native code.

See [Optimization Levels](runtime/optimization.md) for the full level table and debugging considerations.

To keep normal bytecode optimization while disabling the automatic JIT, set the environment variable `TOPAZ_NO_AUTOJIT` to a nonempty value before starting Topaz. This also leaves explicit `@Native` unaffected. Unset the variable to restore automatic JIT eligibility.

## CPU architecture and portability

| Interpreter architecture | Other names | CPU JIT backend |
|---|---|---|
| `x64` | x86-64, x86_64, AMD64 | Emits 64-bit x86 instructions. |
| `arm64` | AArch64 | Emits 64-bit Arm instructions. |

Check `Core.OS.Arch()` for the architecture of the **running interpreter**, not necessarily the physical CPU. For example, an x64 interpreter under emulation reports `x64`. The [preprocessor](lexical-structure/preprocessor.md) also exposes `TARGET_CPU` and `TOPAZ_NATIVE`. The latter reports whether the interpreter build supports native compilation, not whether a particular function or call used it.

Choose the interpreter build for your operating system and architecture. The same source can run on Windows, Linux, and macOS when it uses APIs available on all target platforms. JIT code is generated inside the process for that build's instruction set and calling conventions. It is not a standalone executable or a portable artifact that you can copy to another architecture. Native libraries and platform-specific APIs can impose additional requirements even when the script itself is portable.

To run Topaz inside another application instead of starting the command-line interpreter, [build and embed the shared library](extending-and-embedding.md#host-the-interpreter).
