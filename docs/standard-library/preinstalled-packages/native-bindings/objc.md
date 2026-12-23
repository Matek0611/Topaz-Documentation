---
description: Call the Objective-C runtime on macOS.
tags:
    - Standard Library
    - Preinstalled Packages
    - Native Bindings
---

# ObjC

`ObjC` binds the Objective-C runtime on 64-bit macOS. Use `Runtime` for class and selector lookup and message dispatch, `Types` for native declarations, and `MessageDouble` for its floating-point message bindings. Keep the [Apple](apple.md) package available because the runtime module imports types from it.

```topaz
use ObjC.Runtime(objc_lookUpClass);

var StringClass := objc_lookUpClass(CString('NSString'));
PrintLine(StringClass <> nil);
```

This reports whether the class is registered in the current process. A `false` result is possible when the framework providing the class has not been loaded. Before sending a message, check that the receiver and selector are available and choose a wrapper that matches the native argument and return types. The package notes list the bindings as parse-only.

## Module reference

### `ObjC.Runtime`

Classes, objects, selectors and message sends.

| Topaz helper | Description |
|---|---|
| `GetClass(ClassName: String): Pointer` | The class named ClassName, or nil. |
| `Selector(SelectorName: String): Pointer` | The registered selector for a name such as 'setTitle:'. |

```topaz
function class_addMethod(cls: Pointer, selector: Pointer, implementation: Pointer, encoding: CString): Boolean;
function class_getClassMethod(cls: Pointer, selector: Pointer): Pointer;
function class_getInstanceMethod(cls: Pointer, selector: Pointer): Pointer;
function class_getName(cls: Pointer): Pointer;
function class_getSuperclass(cls: Pointer): Pointer;
function class_respondsToSelector(cls: Pointer, selector: Pointer): Boolean;
function method_getImplementation(method_: Pointer): Pointer;
function method_setImplementation(method_: Pointer, implementation: Pointer): Pointer;
function objc_allocateClassPair(superclass: Pointer, className: CString, extraBytes: LongNatural): Pointer;
function objc_autorelease(objectValue: CFTypeRef): Pointer;
function objc_autoreleasePoolPop(pool: Pointer);
function objc_autoreleasePoolPush(): Pointer;
function objc_disposeClassPair(cls: Pointer);
function objc_getClass(className: CString): Pointer;
function objc_getMetaClass(className: CString): Pointer;
function objc_getProtocol(protocolName: CString): Pointer;
function objc_lookUpClass(className: CString): Pointer;
function objc_msgSend(receiver: Pointer, selector: Pointer): Pointer;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: Boolean): Pointer;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: CString): Pointer;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: CString, b: LongNatural): Pointer;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: Double): Pointer;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: Double, b: Double): Pointer;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: Double, b: Double, c: Double, d: Double): Pointer;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: Integer): Pointer;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: LongInteger): Pointer;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: LongInteger, b: LongInteger): Pointer;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: LongNatural): Pointer;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: Pointer): Pointer;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: Pointer, b: LongInteger): Pointer;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: Pointer, b: LongNatural): Pointer;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: Pointer, b: Pointer): Pointer;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: Pointer, b: Pointer, c: Pointer): Pointer;
function objc_registerClassPair(cls: Pointer);
function objc_release(objectValue: CFTypeRef);
function objc_retain(objectValue: CFTypeRef): Pointer;
function object_getClass(objectValue: CFTypeRef): Pointer;
function object_getClassName(objectValue: CFTypeRef): Pointer;
function sel_getName(selector: Pointer): Pointer;
function sel_registerName(selectorName: CString): Pointer;
```

### `ObjC.MessageDouble`

Message sends that return a `Double`.

```topaz
function objc_msgSend(receiver: Pointer, selector: Pointer): Double;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: Boolean): Double;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: CString): Double;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: CString, b: LongNatural): Double;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: Double): Double;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: Double, b: Double): Double;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: Double, b: Double, c: Double, d: Double): Double;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: Integer): Double;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: LongInteger): Double;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: LongInteger, b: LongInteger): Double;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: LongNatural): Double;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: Pointer): Double;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: Pointer, b: LongInteger): Double;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: Pointer, b: LongNatural): Double;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: Pointer, b: Pointer): Double;
function objc_msgSend(receiver: Pointer, selector: Pointer, a: Pointer, b: Pointer, c: Pointer): Double;
```

### `ObjC.Types`

C type names and structures.

**Types:** `id`, `Class`, `SEL`, `IMP`, `Ivar`, `Protocol`, `ObjCBool`, `NSInteger`, `NSUInteger`, `NSTimeInterval`, `NSRange`, `NSPoint`, `NSSize`, `NSRect`.
