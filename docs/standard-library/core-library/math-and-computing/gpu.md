---
description: "Topaz provides small vector and matrix operations through Core.GPU and compute kernels through the @Kernel attribute."
tags:
    - Standard Library
    - Core Library
    - Development
---

# GPU Computing

Topaz provides small vector and matrix operations through `Core.GPU` and compute kernels through the `@Kernel` attribute. Calling a `Core.GPU` function from ordinary Topaz code performs the calculation on the host. A function marked `@Kernel` uses the kernel execution path.

| If you need to | Use |
|---|---|
| Multiply two small matrices or calculate a vector product | Call `Dot`, `Cross`, or `MatrixMultiply` directly. No kernel declaration is required. |
| Run a supported calculation once and return a scalar | Write a kernel without `GlobalThreadIndex()`. |
| Transform each element independently | Return an array and use `GlobalThreadIndex()` to assign a different result element to each work item. |

## Vector and matrix types

| Element type | Vectors | Square matrices |
|---|---|---|
| [`Integer`](../../../language-reference/inbuilt-types/signed-integers.md) | `Integer2`, `Integer3`, `Integer4` | `Integer2x2`, `Integer3x3`, `Integer4x4` |
| [`Single`](../../../language-reference/inbuilt-types/floating-point-numbers.md) | `Single2`, `Single3`, `Single4` | `Single2x2`, `Single3x3`, `Single4x4` |
| [`Double`](../../../language-reference/inbuilt-types/floating-point-numbers.md) | `Double2`, `Double3`, `Double4` | `Double2x2`, `Double3x3`, `Double4x4` |

Import the type and convert an array literal with exactly the required number of elements. For example, `Single3([1.0, 2.0, 3.0])` creates a three-element vector. A `3x3` matrix takes nine elements, not three nested arrays. Keep the payload length equal to the named shape. The math functions and kernel argument handling check the length, so a type name alone does not make an incorrectly sized array valid.

Matrices use a single, zero-based array in **row-major order**. For an `N`-column matrix, the element in row `R` and column `C` is at `R * N + C`. For example, in `Integer2x2([1, 2, 3, 4])`, element `2` is the first value in the second row.

## `Core.GPU` functions

### `Dot(A, B)`

Multiply corresponding vector elements and sum the products. Both arguments must have the same vector type and contain two, three, or four elements as specified by that type. The result is a scalar of the vector's element type. For example, `Dot(Single3, Single3)` returns `Single`.

```topaz
use Core.GPU(Single3, Dot);

var A := Single3([1.0, 2.0, 3.0]);
var B := Single3([4.0, 5.0, 6.0]);
PrintLine(Dot(A, B) = 32.0);
```

The comparison prints `true` because `1 * 4 + 2 * 5 + 3 * 6` is `32`.

### `Cross(A, B)`

Return the cross product of two matching three-element vectors. The result has the same vector type. Operand order matters. `Cross(A, B)` and `Cross(B, A)` point in opposite directions when the result is nonzero.

```topaz
use Core.GPU(Integer3, Cross);

var X := Integer3([1, 0, 0]);
var Y := Integer3([0, 1, 0]);
var Z := Cross(X, Y);
PrintLine(Z[0], ' ', Z[1], ' ', Z[2]);
```

The output is `0 0 1`.

### `MatrixMultiply(A, B)`

Return the matrix product of two matching `2x2`, `3x3`, or `4x4` matrices. The result has the same matrix type. Each result element is the dot product of a row of `A` and a column of `B`. This is not element-by-element multiplication and exchanging the operands can change the result.

```topaz
use Core.GPU(Integer2x2, MatrixMultiply);

var A := Integer2x2([1, 2, 3, 4]);
var B := Integer2x2([5, 6, 7, 8]);
var Product := MatrixMultiply(A, B);
PrintLine(Product[0], ' ', Product[1]);
PrintLine(Product[2], ' ', Product[3]);
```

```text
19 22
43 50
```

The integer overloads return 32-bit `Integer` elements or scalars, not widened results. Keep inputs in a range where the result fits if overflow would change the meaning of the calculation. For floating-point comparisons across backends, use a tolerance suited to the problem rather than expecting bit-for-bit equality.

## Execute a kernel

### `@Kernel` and `@Kernel([X, Y, Z])`

Apply the attribute to a function with a return value. Call the function using ordinary Topaz call syntax. The call supplies its inputs and returns the completed result to the caller. It does not return a task or expose a device buffer.

Use numeric scalars, Booleans, and supported typed arrays for kernel data. The kernel subset includes arithmetic, comparisons, branches, counted loops, `while` loops, array indexing, and the vector and matrix intrinsics described above. It does not provide general access to the Topaz runtime. Keep string formatting, console output, and arbitrary host calls outside the kernel. `@Kernel` cannot be applied to methods or combined with `@Native`, `@External`, `@Async`, `@VarArgs`, or `@MapArgs`.

The bare attribute defaults to a `[1, 1, 1]` threadgroup. The explicit form takes exactly three integer literals. `X` and `Y` must each be between 1 and 255, `Z` must be between 1 and 64, and the product cannot exceed 1024. These are Topaz limits, not a guarantee that every valid group works on every device. Setting a larger group does not split a loop into parallel work automatically.

### Run a scalar calculation

```topaz
@Kernel
function SumSquares(Values: array of Integer): Integer;
  var I: Integer;
  Result := 0;
  for I := 0..Values.Size() - 1 do
    Result += Values[I] * Values[I];
end;

PrintLine(SumSquares([2, 3, 4]));
```

The output is `29`. Only one work item runs the function body because the kernel does not use a thread index. The loop is useful as a simple reference implementation, but it is not a parallel reduction.

### Constants and helper functions

A kernel can read module constants and call ordinary Topaz functions. The helpers are inlined into the kernel. Helpers may use default parameters, early `exit`, loops, and array arguments, and their locals do not disturb the caller's.

```topaz
const Offset := 7;

function Twice(Value: Integer): Integer;
  Result := Value * 2;
end;

@Kernel([64, 1, 1])
function Shift(Values: array of Integer): array of Integer;
  var I := GlobalThreadIndex();
  Result[I] := Twice(Values[I]) + Offset;
end;

PrintLine(Shift([1, 2, 3]));
```

```text
[9, 11, 13]
```

### Math functions in kernels

| Group | Functions |
|---|---|
| Integer and general | `Abs`, `Min`, `Max`, `Sign` |
| Rounding | `Floor`, `Ceiling`, `Truncate` |
| Powers and logarithms | `Sqrt`, `Exp`, `Ln`, `Log2`, `Log10`, `**` |
| Trigonometry | `Sin`, `Cos`, `Tan`, `ArcSin`, `ArcCos`, `ArcTan` |
| Hyperbolic | `Sinh`, `Cosh`, `Tanh` |
| Floating point | `FAbs`, `PI` |

Import them as usual, for example `use Core.Math(*);`. `Single` values stay in single precision through these functions, so expect small differences from `Double` results.

### `GlobalThreadIndex(): Integer`

Use this intrinsic inside an array-returning kernel. It returns a zero-based, flat index across threadgroups, not an index that starts over in every group. The runtime schedules one logical work item per output element. It guards against extra invocations when the output length is not divisible by the group size.

The return type determines how Topaz sizes the output:

| Return type | Result length |
|---|---|
| Dynamic array, such as `array of Integer` | The length of the first array argument. A dynamic array result requires an array argument. If that argument is empty, the result is empty and no indexed work items are dispatched. |
| Named `Core.GPU` vector or matrix, such as `Integer3` or `Single2x2` | The number of elements in the declared shape. |

Put your primary input array first if there are several arrays. The runtime does not make the other arrays the same length, so validate matching lengths on the host before indexing them in parallel. Give each work item its own output index to avoid overlapping writes.

```topaz
@Kernel([4, 1, 1])
function SquareEach(Values: array of Integer): array of Integer;
  var Index: Integer := GlobalThreadIndex();
  Result[Index] := Values[Index] * Values[Index];
end;

var Squared := SquareEach([1, 2, 3, 4, 5, 6]);
for var Value in Squared do
  PrintLine(Value);
```

The output is `1`, `4`, `9`, `16`, `25`, and `36` on separate lines. The six-element result needs two four-thread groups. Only six work items contribute values. No thread should also loop over every element of `Values` in this pattern.

:::compatibility
{
  "Windows": [
    {"feature": "Kernel execution", "support": "full", "version": "Direct3D 12. 64-bit integers need device and compiler support"}
  ],
  "macOS": [
    {"feature": "Kernel execution", "support": "partial", "version": "Metal. Kernels that use Double values are not supported"}
  ],
  "Linux": [
    {"feature": "Kernel execution", "support": "full", "version": "Vulkan, OpenCL, or CPU fallback. Device and compiler capabilities apply"}
  ]
}
:::

On Windows, 64-bit integer kernel operations require a Direct3D 12 device and compiler path that support shader 64-bit integers. This is not available on every device. On Linux, Vulkan enables 64-bit shader integers only when the selected device advertises support. Metal kernel translation is not implemented in the current interpreter, so `@Kernel` execution is unavailable on macOS. These kernel limitations do not apply to ordinary calls to `Core.GPU` math functions, which run on the host. Backend availability and floating-point behavior depend on the build, driver, and device.

### Select a backend on Linux

The default order is Vulkan, OpenCL, then CPU. Set `TOPAZ_GPU_BACKEND` before launching Topaz to specify a comma-separated order using `vulkan`, `opencl`, and `cpu`. An explicit list containing recognized names replaces the default order. Set `TOPAZ_GPU_DEBUG=1` to report backend failures and unavailable backends on standard error.

```sh
TOPAZ_GPU_BACKEND=cpu topaz square-each.tpz
TOPAZ_GPU_BACKEND=vulkan TOPAZ_GPU_DEBUG=1 topaz square-each.tpz
```

The first command tests the CPU path. The second requires Vulkan rather than falling back to OpenCL or the CPU backend. A successful call under default settings alone does not establish that a hardware GPU ran it.

## Diagnose failures and measure performance

| Symptom | What to check |
|---|---|
| A kernel is rejected before it runs | Check the function signature, the operations used in its body, the threadgroup dimensions, and the platform restrictions. |
| A vector or matrix operation fails | Check both operand types and element counts. An `NxN` matrix needs exactly `N * N` elements. |
| The output length is unexpected | Check which argument is the first array. For element-wise kernels, return an array and write `Result[GlobalThreadIndex()]` or its indexed equivalent. |
| A kernel loads but cannot run | Check the backend's runtime and device support. On Linux, request debug output to see failures that otherwise lead to fallback. |
| The kernel is slower than ordinary Topaz code | Benchmark representative input sizes. Calls copy data into input buffers and copy back the output, so small calculations may not benefit from dispatch. |

Compare results against an ordinary Topaz implementation before measuring speed. For a parallel transform, test lengths smaller than a group, exactly one group, and one element past a group boundary.
