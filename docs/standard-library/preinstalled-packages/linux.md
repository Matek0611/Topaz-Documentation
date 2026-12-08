---
tags:
    - Standard Library
---

# Linux

The `Linux` package exposes kernel interfaces that are not shared with macOS. Use it alongside [Unix](unix.md) when an application specifically needs Linux descriptor-based event handling.

| Module | Use it to |
|---|---|
| `Epoll` | Register file descriptors and wait for readiness with `epoll_create1`, `epoll_ctl`, and `epoll_wait`. |
| `Events` | Create descriptors for notifications with `eventfd` or timer expiration with `timerfd_create`. |
| `Inotify` | Watch files or directories for Linux filesystem notifications. |
| `Kernel`, `Types` | Access additional Linux bindings and native declarations. |

For example, `epoll_create1(EPOLL_CLOEXEC)` creates a descriptor for an epoll instance. Check for a negative result before registering anything and close a successfully created descriptor when finished. The binding targets 64-bit Linux and uses `libc.so.6`. The package notes list it as parse-only.
