---
tags:
    - Standard Library
---

# ObjC

`ObjC` binds the Objective-C runtime on 64-bit macOS. Use `Runtime` for class and selector lookup and message dispatch, `Types` for native declarations, and `MessageDouble` for its floating-point message bindings. Keep the [Apple](apple.md) package available because the runtime module imports types from it.

```topaz
use ObjC.Runtime(objc_lookUpClass);

var StringClass := objc_lookUpClass(CString('NSString'));
PrintLine(StringClass <> nil);
```

This reports whether the class is registered in the current process. A `false` result is possible when the framework providing the class has not been loaded. Before sending a message, check that the receiver and selector are available and choose a wrapper that matches the native argument and return types. The package notes list the bindings as parse-only.
