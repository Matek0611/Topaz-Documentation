---
tags:
    - Standard Library
    - Core Library
    - Development
---

# GPU Computing

`Core.GPU` defines fixed-size numerical vector and matrix types. `Dot` accepts two matching vectors of length 2, 3, or 4. `Cross` accepts two matching three-element vectors. `MatrixMultiply` accepts matching square matrices of size 2, 3, or 4. These operations have `Integer`, `Single`, and `Double` variants. Matrix elements are stored in row-major order.

```topaz
use Core.GPU(Single3, Dot);

var A := Single3([1.0, 2.0, 3.0]);
var B := Single3([4.0, 5.0, 6.0]);
PrintLine(Dot(A, B) = 32.0);
```

The comparison prints `true`. This is an ordinary Topaz call to a vector helper, not a kernel dispatch.

## Execute a kernel

Use `@Kernel` on a function to request kernel execution. The function must use the kernel subset of Topaz rather than assuming that every runtime feature is available on a compute device. Compare results with an ordinary Topaz implementation when validating a kernel, especially for floating-point math.

:::compatibility
{
  "Windows": [{"feature": "Kernel backend in source", "support": "partial", "version": "Direct3D 12"}],
  "macOS": [{"feature": "Kernel backend in source", "support": "partial", "version": "Metal"}],
  "Linux": [{"feature": "Kernel backend in source", "support": "partial", "version": "Vulkan, OpenCL, or CPU fallback"}]
}
:::

Backend availability depends on the build, drivers, and device. On Linux the runtime can fall back to CPU execution. An imported module or a successful kernel call is not evidence that a hardware GPU executed it.
