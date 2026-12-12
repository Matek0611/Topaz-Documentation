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
