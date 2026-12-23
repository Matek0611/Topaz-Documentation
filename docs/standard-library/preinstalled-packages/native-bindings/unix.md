---
description: Call POSIX functions on Linux and macOS.
tags:
    - Standard Library
    - Preinstalled Packages
    - Native Bindings
---

# Unix

`Unix` binds POSIX APIs for 64-bit Linux and macOS. Use it when you need direct access to file descriptors, native process IDs, or operating-system flags. Prefer [Core.OS](../../core-library/operating-system-services/index.md) and [file handling](../../core-library/files-streams-and-console/files.md) for portable application code.

| Modules | Purpose |
|---|---|
| `Unistd`, `Fcntl`, `Stat`, `Dirent` | File descriptors, file metadata, and directory traversal |
| `Wait`, `Signal`, `Pthread` | Child process status, signals, and native threads |
| `Socket`, `Poll` | Socket operations and descriptor readiness |
| `Mman`, `Dlfcn`, `Environ`, `Time`, `Types` | Memory mappings, dynamic loading, environment, clocks, and ABI types |

```topaz
use Unix.Unistd(getpid);

PrintLine(getpid());
```

On a supported system, this prints the current process ID. The value changes between runs. Use `Unix.Types` for native signatures instead of assuming the type widths. For kernel facilities specific to Linux, see [Linux](linux.md).

## Module reference

### `Unix.Unistd`

File descriptors, processes, users and the working directory.

**Constants:** `STDIN_FILENO`, `STDOUT_FILENO`, `STDERR_FILENO`, `R_OK`, `W_OK`, `X_OK`, `F_OK`, `SEEK_SET`, `SEEK_CUR`, `SEEK_END`.

```topaz
function _exit(status: Integer);
function access(path: CString, mode: Integer): Integer;
function alarm(seconds: Natural): Natural;
function chdir(path: CString): Integer;
function chown(path: CString, owner: uid_t, group: gid_t): Integer;
function close(fd: Integer): Integer;
function dup(fd: Integer): Integer;
function dup2(fd: Integer, target: Integer): Integer;
function execv(path: CString, argv: Pointer): Integer;
function execvp(file_: CString, argv: Pointer): Integer;
function fork(): pid_t;
function fsync(fd: Integer): Integer;
function ftruncate(fd: Integer, length: off_t): Integer;
function getcwd(buffer: Pointer, size: size_t): Pointer;
function getegid(): gid_t;
function geteuid(): uid_t;
function getgid(): gid_t;
function gethostname(buffer: Pointer, size: size_t): Integer;
function getlogin(): Pointer;
function getpgrp(): pid_t;
function getpid(): pid_t;
function getppid(): pid_t;
function getuid(): uid_t;
function isatty(fd: Integer): Integer;
function link(target: CString, linkPath: CString): Integer;
function lseek(fd: Integer, offset: off_t, whence: Integer): off_t;
function nice(increment: Integer): Integer;
function pipe(descriptors: Pointer): Integer;
function pread(fd: Integer, buffer: Pointer, count: size_t, offset: off_t): ssize_t;
function pwrite(fd: Integer, buffer: Pointer, count: size_t, offset: off_t): ssize_t;
function read(fd: Integer, buffer: Pointer, count: size_t): ssize_t;
function readlink(path: CString, buffer: Pointer, size: size_t): ssize_t;
function rmdir(path: CString): Integer;
function setgid(gid: gid_t): Integer;
function setsid(): pid_t;
function setuid(uid: uid_t): Integer;
function sleep(seconds: Natural): Natural;
function symlink(target: CString, linkPath: CString): Integer;
function sync();
function sysconf(parameter: Integer): LongInteger;
function truncate(path: CString, length: off_t): Integer;
function ttyname(fd: Integer): Pointer;
function unlink(path: CString): Integer;
function usleep(microseconds: useconds_t): Integer;
function write(fd: Integer, buffer: CString, count: size_t): ssize_t;
function write(fd: Integer, buffer: Pointer, count: size_t): ssize_t;
```

### `Unix.Fcntl`

Opening files and changing descriptor flags.

**Constants:** `O_RDONLY`, `O_WRONLY`, `O_RDWR`, `F_DUPFD`, `F_GETFD`, `F_SETFD`, `F_GETFL`, `F_SETFL`, `FD_CLOEXEC`, `O_CREAT`, `O_EXCL`, `O_TRUNC`, `O_APPEND`, `O_NONBLOCK`.

```topaz
function creat(path: CString, mode: mode_t): Integer;
function fcntl(fd: Integer, command: Integer): Integer;
function flock(fd: Integer, operation: Integer): Integer;
function open(path: CString, flags: Integer): Integer;
```

### `Unix.Stat`

File metadata and permissions.

**Types:** `stat_t`.

```topaz
function chmod(path: CString, mode: mode_t): Integer;
function fchmod(fd: Integer, mode: mode_t): Integer;
function fstat(fd: Integer, ref info: stat_t): Integer;
function lstat(path: CString, ref info: stat_t): Integer;
function mkdir(path: CString, mode: mode_t): Integer;
function mkfifo(path: CString, mode: mode_t): Integer;
function stat(path: CString, ref info: stat_t): Integer;
function umask(mask: mode_t): mode_t;
```

### `Unix.Dirent`

Reading directories.

**Types:** `dirent`.

**Constants:** `D_NAME_OFFSET`.

| Topaz helper | Description |
|---|---|
| `EntryName(Entry: Pointer): String` | The file name of an entry returned by readdir. |

```topaz
function closedir(directory: Pointer): Integer;
function opendir(path: CString): DIR_PTR;
function readdir(directory: Pointer): Pointer;
function rewinddir(directory: Pointer);
```

### `Unix.Wait`

Waiting for child processes.

**Constants:** `WNOHANG`.

```topaz
function wait(ref status: Integer): pid_t;
function waitpid(pid: pid_t, ref status: Integer, options: Integer): pid_t;
```

### `Unix.Signal`

Sending and handling signals.

**Constants:** `SIGHUP`, `SIGINT`, `SIGQUIT`, `SIGKILL`, `SIGPIPE`, `SIGALRM`, `SIGTERM`, `SIGUSR1`, `SIGUSR2`, `SIGCHLD`.

```topaz
function kill(pid: pid_t, signalNumber: Integer): Integer;
function signal(signalNumber: Integer, handler: Pointer): Pointer;
```

### `Unix.Pthread`

Native threads and mutexes.

```topaz
function pthread_create(thread: Pointer, attributes: Pointer, start: Pointer, argument: Pointer): Integer;
function pthread_detach(thread: pthread_t): Integer;
function pthread_join(thread: pthread_t, result_: Pointer): Integer;
function pthread_mutex_destroy(mutex: Pointer): Integer;
function pthread_mutex_init(mutex: Pointer, attributes: Pointer): Integer;
function pthread_mutex_lock(mutex: Pointer): Integer;
function pthread_mutex_trylock(mutex: Pointer): Integer;
function pthread_mutex_unlock(mutex: Pointer): Integer;
function pthread_self(): pthread_t;
```

### `Unix.Socket`

Network sockets and address conversion.

**Constants:** `AF_UNIX`, `AF_INET`, `SOCK_STREAM`, `SOCK_DGRAM`, `IPPROTO_TCP`, `IPPROTO_UDP`, `SHUT_RD`, `SHUT_WR`, `SHUT_RDWR`, `AF_INET6`, `SOL_SOCKET`, `SO_REUSEADDR`.

```topaz
function accept(fd: Integer, address: Pointer, length: Pointer): Integer;
function bind(fd: Integer, address: Pointer, length: socklen_t): Integer;
function bind(fd: Integer, ref address: sockaddr_in, length: socklen_t): Integer;
function connect(fd: Integer, address: Pointer, length: socklen_t): Integer;
function connect(fd: Integer, ref address: sockaddr_in, length: socklen_t): Integer;
function freeaddrinfo(results: Pointer);
function gai_strerror(code: Integer): Pointer;
function getaddrinfo(node: CString, service: CString, hints: Pointer, results: Pointer): Integer;
function getpeername(fd: Integer, address: Pointer, length: Pointer): Integer;
function getsockname(fd: Integer, address: Pointer, length: Pointer): Integer;
function getsockopt(fd: Integer, level: Integer, option: Integer, content: Pointer, length: Pointer): Integer;
function htonl(hostValue: Natural): Natural;
function htons(hostValue: SmallNatural): SmallNatural;
function inet_addr(address: CString): Natural;
function inet_ntop(family: Integer, source: Pointer, target: Pointer, size: socklen_t): Pointer;
function inet_pton(family: Integer, source: CString, target: Pointer): Integer;
function listen(fd: Integer, backlog: Integer): Integer;
function ntohl(netValue: Natural): Natural;
function ntohs(netValue: SmallNatural): SmallNatural;
function recv(fd: Integer, buffer: Pointer, length: size_t, flags: Integer): ssize_t;
function recvfrom(fd: Integer, buffer: Pointer, length: size_t, flags: Integer, address: Pointer, addressLength: Pointer): ssize_t;
function send(fd: Integer, buffer: Pointer, length: size_t, flags: Integer): ssize_t;
function sendto(fd: Integer, buffer: Pointer, length: size_t, flags: Integer, address: Pointer, addressLength: socklen_t): ssize_t;
function setsockopt(fd: Integer, level: Integer, option: Integer, content: Pointer, length: socklen_t): Integer;
function shutdown(fd: Integer, how: Integer): Integer;
function socket(domain: Integer, kind: Integer, protocol: Integer): Integer;
function socketpair(domain: Integer, kind: Integer, protocol: Integer, descriptors: Pointer): Integer;
```

### `Unix.Poll`

Waiting for several descriptors.

**Constants:** `POLLIN`, `POLLPRI`, `POLLOUT`, `POLLERR`, `POLLHUP`.

```topaz
function poll(descriptors: Pointer, count: nfds_t, timeout: Integer): Integer;
function poll(ref descriptor: pollfd, count: nfds_t, timeout: Integer): Integer;
```

### `Unix.Mman`

Memory mapping.

**Constants:** `PROT_NONE`, `PROT_READ`, `PROT_WRITE`, `PROT_EXEC`, `MAP_SHARED`, `MAP_PRIVATE`, `MAP_ANONYMOUS`.

```topaz
function mmap(address: Pointer, length: size_t, protection: Integer, flags: Integer, fd: Integer, offset: off_t): Pointer;
function mprotect(address: Pointer, length: size_t, protection: Integer): Integer;
function msync(address: Pointer, length: size_t, flags: Integer): Integer;
function munmap(address: Pointer, length: size_t): Integer;
function shm_open(objectName: CString, flags: Integer): Integer;
function shm_unlink(objectName: CString): Integer;
```

### `Unix.Dlfcn`

Loading shared libraries.

**Constants:** `RTLD_LAZY`, `RTLD_NOW`, `RTLD_GLOBAL`, `RTLD_LOCAL`.

```topaz
function dlclose(library: Pointer): Integer;
function dlerror(): Pointer;
function dlopen(path: CString, mode: Integer): Pointer;
function dlsym(library: Pointer, symbol: CString): Pointer;
```

### `Unix.Environ`

Environment variables.

```topaz
function mkstemp(template: Pointer): Integer;
function pclose(stream: Pointer): Integer;
function popen(command: CString, mode: CString): Pointer;
function realpath(path: CString, resolved: Pointer): Pointer;
function setenv(variable: CString, content: CString, overwrite: Integer): Integer;
function uname(info: Pointer): Integer;
function unsetenv(variable: CString): Integer;
```

### `Unix.Time`

Clocks and sleeping.

**Constants:** `CLOCK_REALTIME`, `CLOCK_MONOTONIC`.

```topaz
function clock_getres(clockId: clockid_t, ref value_: timespec): Integer;
function clock_gettime(clockId: clockid_t, ref value_: timespec): Integer;
function getrlimit(resource: Integer, ref limits: rlimit): Integer;
function gettimeofday(ref value_: timeval, zone: Pointer): Integer;
function nanosleep(ref request: timespec, ref remaining: timespec): Integer;
function readv(fd: Integer, ref vector: iovec, count: Integer): ssize_t;
function setrlimit(resource: Integer, ref limits: rlimit): Integer;
function writev(fd: Integer, ref vector: iovec, count: Integer): ssize_t;
```

### `Unix.Types`

C type names and structures.

**Types:** `pid_t`, `uid_t`, `gid_t`, `mode_t`, `off_t`, `socklen_t`, `ssize_t`, `size_t`, `useconds_t`, `suseconds_t`, `pthread_t`, `dev_t`, `ino_t`, `blksize_t`, `blkcnt_t`, `time_t`, `clockid_t`, `nfds_t`, `rlim_t`, `sa_family_t`, `in_port_t`, `in_addr_t`, `DIR_PTR`, `timespec`, `timeval`, `pollfd`, `iovec`, `rlimit`, `sockaddr`, `sockaddr_in`, `addrinfo`.
