---
description: Call Linux kernel interfaces that macOS does not have.
tags:
    - Standard Library
    - Preinstalled Packages
    - Native Bindings
---

# Linux

The `Linux` package exposes kernel interfaces that are not shared with macOS. Use it alongside [Unix](unix.md) when an application specifically needs Linux descriptor-based event handling.

| Module | Use it to |
|---|---|
| `Epoll` | Register file descriptors and wait for readiness with `epoll_create1`, `epoll_ctl`, and `epoll_wait`. |
| `Events` | Create descriptors for notifications with `eventfd` or timer expiration with `timerfd_create`. |
| `Inotify` | Watch files or directories for Linux filesystem notifications. |
| `Kernel`, `Types` | Access additional Linux bindings and native declarations. |

## Create and close an epoll descriptor

```topaz
use Linux.Epoll(epoll_create1, EPOLL_CLOEXEC);
use Unix.Unistd(close);

var Poller := epoll_create1(EPOLL_CLOEXEC);
if Poller < 0 then
  PrintLine('Could not create an epoll descriptor.')
else begin
  try
    PrintLine('Epoll descriptor opened.');
  finally
    if close(Poller) <> 0 then
      PrintLine('Could not close the epoll descriptor.');
  end;
end;
```

`EPOLL_CLOEXEC` marks the descriptor to close on a successful `exec`. It does not replace `close` in the current process. The example creates the polling descriptor but does not register any watched descriptors.

### Native return values

| Function | Return value |
|---|---|
| `epoll_create1(Flags)` | An epoll descriptor on success or a negative value on failure. |
| `epoll_ctl(EpollFd, Operation, Fd, Event)` | Zero on success or a negative value on failure. |
| `epoll_wait(EpollFd, Events, Maximum, Timeout)` | The number of events returned, zero when the timeout expires, or a negative value on failure. |

The binding targets 64-bit Linux and uses `libc.so.6`. The package notes list it as parse-only. The example requires a Linux runtime to verify those results.

## Module reference

### `Linux.Epoll`

Waiting for many descriptors.

**Types:** `epoll_event`, `epoll_events`.

**Constants:** `EPOLL_CTL_ADD`, `EPOLL_CTL_DEL`, `EPOLL_CTL_MOD`, `EPOLLIN`, `EPOLLOUT`, `EPOLLERR`, `EPOLLHUP`, `EPOLL_CLOEXEC`.

```topaz
function epoll_create1(flags: Integer): Integer;
function epoll_ctl(epollFd: Integer, operation: Integer, fd: Integer, event_: Pointer): Integer;
function epoll_ctl(epollFd: Integer, operation: Integer, fd: Integer, ref event_: epoll_event): Integer;
function epoll_wait(epollFd: Integer, events: Pointer, maximum: Integer, timeout: Integer): Integer;
function epoll_wait(epollFd: Integer, ref events: epoll_events, maximum: Integer, timeout: Integer): Integer;
```

### `Linux.Events`

Notification and timer descriptors.

**Constants:** `EFD_CLOEXEC`, `EFD_NONBLOCK`, `CLOCK_REALTIME`, `CLOCK_MONOTONIC`, `TFD_CLOEXEC`.

```topaz
function eventfd(initial: Natural, flags: Integer): Integer;
function signalfd(fd: Integer, mask: Pointer, flags: Integer): Integer;
function timerfd_create(clockId: Integer, flags: Integer): Integer;
function timerfd_gettime(fd: Integer, ref currentValue: itimerspec): Integer;
function timerfd_settime(fd: Integer, flags: Integer, ref newValue: itimerspec, oldValue: Pointer): Integer;
```

### `Linux.Inotify`

Watching files and folders for changes.

**Constants:** `IN_ACCESS`, `IN_MODIFY`, `IN_CLOSE_WRITE`, `IN_OPEN`, `IN_MOVED_FROM`, `IN_MOVED_TO`, `IN_CREATE`, `IN_DELETE`.

```topaz
function inotify_add_watch(fd: Integer, path: CString, mask: Natural): Integer;
function inotify_init1(flags: Integer): Integer;
function inotify_rm_watch(fd: Integer, watch: Integer): Integer;
```

### `Linux.Kernel`

Other kernel functions.

```topaz
function get_avphys_pages(): LongInteger;
function get_nprocs(): Integer;
function get_nprocs_conf(): Integer;
function get_phys_pages(): LongInteger;
function getauxval(kind: LongNatural): LongNatural;
function getrandom(buffer: Pointer, length: size_t, flags: Natural): ssize_t;
function gettid(): Integer;
function memfd_create(label: CString, flags: Natural): Integer;
function prctl(option: Integer): Integer;
function sched_getcpu(): Integer;
function sched_yield(): Integer;
function sendfile(target: Integer, source: Integer, offset: Pointer, count: size_t): ssize_t;
function sysinfo(ref info: sysinfo_t): Integer;
```

### `Linux.Types`

C type names.

**Types:** `itimerspec`, `sysinfo_t`, `inotify_event`.
