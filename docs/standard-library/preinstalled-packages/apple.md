---
tags:
    - Standard Library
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
