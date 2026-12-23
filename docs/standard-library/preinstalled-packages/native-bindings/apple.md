---
description: Call Core Foundation, Core Graphics and other native APIs on macOS.
tags:
    - Standard Library
    - Preinstalled Packages
    - Native Bindings
---

# Apple

`Apple` exposes native APIs for 64-bit macOS. Use it when you need to work with framework objects or functions not exposed by Topaz's cross-platform APIs.

| Module | Purpose |
|---|---|
| `CoreFoundation` | Native strings, collections, data, and object lifetime |
| `CoreGraphics` | Core Graphics bindings |
| `Dispatch` | Grand Central Dispatch bindings |
| `Security` | Security framework bindings |
| `LibSystem`, `Types` | System library calls and shared native types |

Match the framework's ownership rules. For example, keep a Core Foundation object alive while using it, and call `CFRelease` when you are finished with a reference that you own. Do not assume that a borrowed reference needs releasing. Use [ObjC](objc.md) for Objective-C classes and messages rather than Core Foundation calls. The package notes list the bindings as parse-only.

## Module reference

### `Apple.CoreFoundation`

Strings, collections, data and object lifetime.

**Constants:** `kCFStringEncodingUTF8`, `kCFStringEncodingASCII`, `kCFNumberSInt32Type`, `kCFNumberSInt64Type`, `kCFNumberDoubleType`.

| Topaz helper | Description |
|---|---|
| `ToText(Value: Pointer): String` | Copies a CFString into a Topaz string. `nil` gives an empty string. Does not release Value. |

```topaz
function CFAbsoluteTimeGetCurrent(): Double;
function CFArrayAppendValue(array_: CFArrayRef, item: Pointer);
function CFArrayCreate(allocator: CFAllocatorRef, values: Pointer, count: LongInteger, callbacks: Pointer): Pointer;
function CFArrayCreateMutable(allocator: CFAllocatorRef, capacity: LongInteger, callbacks: Pointer): Pointer;
function CFArrayGetCount(array_: CFArrayRef): LongInteger;
function CFArrayGetValueAtIndex(array_: CFArrayRef, index: LongInteger): Pointer;
function CFBundleGetMainBundle(): Pointer;
function CFCopyDescription(objectValue: CFTypeRef): CFStringRef;
function CFDataCreate(allocator: CFAllocatorRef, bytes: Pointer, length_: LongInteger): CFDataRef;
function CFDataGetBytePtr(data: Pointer): Pointer;
function CFDataGetLength(data: Pointer): LongInteger;
function CFDictionaryCreateMutable(allocator: CFAllocatorRef, capacity: LongInteger, keyCallbacks: Pointer, valueCallbacks: Pointer): Pointer;
function CFDictionaryGetCount(dictionary: CFDictionaryRef): LongInteger;
function CFDictionaryGetValue(dictionary: CFDictionaryRef, key: Pointer): Pointer;
function CFDictionarySetValue(dictionary: CFDictionaryRef, key: Pointer, item: Pointer);
function CFEqual(left: Pointer, right: Pointer): Boolean;
function CFGetRetainCount(objectValue: CFTypeRef): LongInteger;
function CFGetTypeID(objectValue: CFTypeRef): LongNatural;
function CFHash(objectValue: CFTypeRef): LongNatural;
function CFNumberCreate(allocator: CFAllocatorRef, kind: LongInteger, ref content: Double): CFNumberRef;
function CFNumberCreate(allocator: CFAllocatorRef, kind: LongInteger, ref content: Integer): CFNumberRef;
function CFNumberCreate(allocator: CFAllocatorRef, kind: LongInteger, ref content: LongInteger): CFNumberRef;
function CFNumberGetValue(number: CFNumberRef, kind: LongInteger, ref content: Double): Boolean;
function CFNumberGetValue(number: CFNumberRef, kind: LongInteger, ref content: Integer): Boolean;
function CFNumberGetValue(number: CFNumberRef, kind: LongInteger, ref content: LongInteger): Boolean;
function CFRelease(objectValue: CFTypeRef);
function CFRetain(objectValue: CFTypeRef): Pointer;
function CFRunLoopGetCurrent(): Pointer;
function CFRunLoopRun();
function CFRunLoopStop(runLoop: Pointer);
function CFShow(objectValue: CFTypeRef);
function CFStringCompare(left: Pointer, right: Pointer, options: LongNatural): LongInteger;
function CFStringCreateWithCString(allocator: CFAllocatorRef, text: CString, encoding: Natural): CFStringRef;
function CFStringGetCString(text: CFStringRef, buffer: Pointer, size: LongInteger, encoding: Natural): Boolean;
function CFStringGetLength(text: CFStringRef): CFIndex;
function CFStringGetMaximumSizeForEncoding(length_: LongInteger, encoding: Natural): LongInteger;
function CFStringGetTypeID(): LongNatural;
function CFURLCreateWithFileSystemPath(allocator: CFAllocatorRef, path: Pointer, style: LongInteger, isDirectory: Boolean): Pointer;
function CFUUIDCreate(allocator: CFAllocatorRef): Pointer;
function CFUUIDCreateString(allocator: CFAllocatorRef, uuid: Pointer): CFStringRef;
```

### `Apple.CoreGraphics`

Displays, colors, images and drawing contexts.

```topaz
function CGBitmapContextCreate(data: Pointer, width: LongNatural, height: LongNatural, bitsPerComponent: LongNatural, bytesPerRow: LongNatural, space: Pointer, info: Natural): Pointer;
function CGBitmapContextCreateImage(context: CGContextRef): Pointer;
function CGColorSpaceCreateDeviceRGB(): Pointer;
function CGColorSpaceRelease(space: Pointer);
function CGContextAddLineToPoint(context: CGContextRef, x: Double, y: Double);
function CGContextFillPath(context: CGContextRef);
function CGContextFillRect(context: CGContextRef, rect: CGRect);
function CGContextMoveToPoint(context: CGContextRef, x: Double, y: Double);
function CGContextRelease(context: CGContextRef);
function CGContextSetLineWidth(context: CGContextRef, width: Double);
function CGContextSetRGBFillColor(context: CGContextRef, red: Double, green: Double, blue: Double, alpha: Double);
function CGContextSetRGBStrokeColor(context: CGContextRef, red: Double, green: Double, blue: Double, alpha: Double);
function CGContextStrokePath(context: CGContextRef);
function CGContextStrokeRect(context: CGContextRef, rect: CGRect);
function CGDisplayPixelsHigh(display: Natural): LongNatural;
function CGDisplayPixelsWide(display: Natural): LongNatural;
function CGDisplayRotation(display: Natural): Double;
function CGGetActiveDisplayList(maximum: Natural, displays: Pointer, ref count: Natural): Integer;
function CGImageRelease(image: Pointer);
function CGMainDisplayID(): CGDirectDisplayID;
```

### `Apple.Dispatch`

Grand Central Dispatch queues, groups and semaphores.

**Constants:** `QOS_CLASS_USER_INTERACTIVE`, `QOS_CLASS_DEFAULT`, `QOS_CLASS_BACKGROUND`.

```topaz
function dispatch_async_f(queue: dispatch_queue_t, context: Pointer, work: Pointer);
function dispatch_get_global_queue(identifier: LongInteger, flags: LongNatural): Pointer;
function dispatch_group_async_f(group: dispatch_group_t, queue: dispatch_queue_t, context: Pointer, work: Pointer);
function dispatch_group_create(): Pointer;
function dispatch_group_wait(group: dispatch_group_t, timeout: LongNatural): LongInteger;
function dispatch_queue_create(label: CString, attributes: Pointer): Pointer;
function dispatch_release(objectValue: CFTypeRef);
function dispatch_semaphore_create(initial: LongInteger): Pointer;
function dispatch_semaphore_signal(semaphore: dispatch_semaphore_t): LongInteger;
function dispatch_semaphore_wait(semaphore: dispatch_semaphore_t, timeout: LongNatural): LongInteger;
function dispatch_sync_f(queue: dispatch_queue_t, context: Pointer, work: Pointer);
function dispatch_time(base: LongNatural, delta: LongInteger): LongNatural;
```

### `Apple.Security`

Secure random data.

```topaz
function SecCopyErrorMessageString(status: Integer, reserved: Pointer): Pointer;
function SecRandomCopyBytes(source: Pointer, count: LongNatural, bytes: Pointer): Integer;
```

### `Apple.LibSystem`

System information and process functions.

```topaz
function _NSGetExecutablePath(buffer: Pointer, ref size: Natural): Integer;
function arc4random(): Natural;
function arc4random_buf(buffer: Pointer, count: LongNatural);
function arc4random_uniform(bound: Natural): Natural;
function gethostuuid(uuid: Pointer, timeout: Pointer): Integer;
function mach_absolute_time(): LongNatural;
function mach_timebase_info(ref info: mach_timebase_info_data_t): kern_return_t;
function proc_pidpath(pid: Integer, buffer: Pointer, size: Natural): Integer;
function sysctlbyname(setting: CString, oldValue: Pointer, oldLength: Pointer, newValue: Pointer, newLength: LongNatural): Integer;
```

### `Apple.Types`

C type names and structures.

**Types:** `CFTypeRef`, `CFAllocatorRef`, `CFStringRef`, `CFNumberRef`, `CFDataRef`, `CFArrayRef`, `CFMutableArrayRef`, `CFDictionaryRef`, `CFMutableDictionaryRef`, `CFUUIDRef`, `CFBundleRef`, `CFRunLoopRef`, `CFURLRef`, `CFIndex`, `CFTypeID`, `CFHashCode`, `CFOptionFlags`, `CFStringEncoding`, `CFTimeInterval`, `CFAbsoluteTime`, `CGFloat`, `CGDirectDisplayID`, `CGError`, `CGContextRef`, `CGColorSpaceRef`, `CGImageRef`, `dispatch_queue_t`, `dispatch_group_t`, `dispatch_semaphore_t`, `dispatch_time_t`, `dispatch_function_t`, `OSStatus`, `kern_return_t`, `CFRange`, `CGPoint`, `CGSize`, `CGRect`, `CGAffineTransform`, `mach_timebase_info_data_t`.
