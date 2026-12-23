---
description: Call Win32 functions from Topaz.
tags:
    - Standard Library
    - Preinstalled Packages
    - Native Bindings
---

# Windows

`Windows` exposes Win32 calls and Topaz wrappers for Windows-specific behavior. For example, use `SystemApi` to query system details through Win32. Prefer [Core.OS](../../core-library/operating-system-services/index.md) when the same code should run outside Windows.

| Modules | Purpose |
|---|---|
| `Kernel32`, `Files`, `SystemApi` | Files, environment, system queries, and other base services |
| `User32`, `Gdi32` | Windows, messages, and drawing |
| `Advapi32`, `Shell32` | Registry and shell integration |
| `Ws2_32`, `Types` | Winsock and native types |

```topaz
use Windows.SystemApi(ProcessorCount);

PrintLine(ProcessorCount() > 0);
```

On a supported host, the comparison prints `true`. The wrapper counts logical processors across processor groups. Use `Windows.Types` for Win32 structures and pass them with `ref` when required by the binding. The package is partly tested on Windows x64.

## Module reference

### `Windows.Kernel32`

Processes, threads, memory, files, the console, time and system information.

**Constants:** `GENERIC_READ`, `GENERIC_WRITE`, `FILE_SHARE_READ`, `FILE_SHARE_WRITE`, `FILE_SHARE_DELETE`, `CREATE_NEW`, `CREATE_ALWAYS`, `OPEN_EXISTING`, `OPEN_ALWAYS`, `TRUNCATE_EXISTING`, `FILE_ATTRIBUTE_READONLY`, `FILE_ATTRIBUTE_HIDDEN`, `FILE_ATTRIBUTE_SYSTEM`, `FILE_ATTRIBUTE_DIRECTORY`, `FILE_ATTRIBUTE_ARCHIVE`, `FILE_ATTRIBUTE_NORMAL`, `INVALID_FILE_ATTRIBUTES`, `MOVEFILE_REPLACE_EXISTING`, `MOVEFILE_COPY_ALLOWED`, `FILE_BEGIN`, `FILE_CURRENT`, `FILE_END`, `STD_INPUT_HANDLE`, `STD_OUTPUT_HANDLE`, `STD_ERROR_HANDLE`, `MEM_COMMIT`, `MEM_RESERVE`, `MEM_RELEASE`, `PAGE_NOACCESS`, `PAGE_READONLY`, `PAGE_READWRITE`, `INFINITE`, `WAIT_OBJECT_0`, `WAIT_TIMEOUT`, `WAIT_FAILED`, `PROCESS_TERMINATE`, `PROCESS_QUERY_LIMITED_INFORMATION`, `SYNCHRONIZE`, `CP_ACP`, `CP_UTF8`, `GMEM_MOVEABLE`, `ERROR_SUCCESS`, `ERROR_FILE_NOT_FOUND`, `ERROR_ACCESS_DENIED`.

```topaz
function Beep(frequency: DWORD, duration: DWORD): BOOL;
function CloseHandle(objectValue: HANDLE): BOOL;
function CopyFileW(source: CWideString, target: CWideString, failIfExists: BOOL): BOOL;
function CreateDirectoryW(path: CWideString, security: Pointer): BOOL;
function CreateEventW(security: Pointer, manualReset: BOOL, initialState: BOOL, eventName: CWideString): HANDLE;
function CreateEventW(security: Pointer, manualReset: BOOL, initialState: BOOL, eventName: Pointer): HANDLE;
function CreateFileW(path: CWideString, access: DWORD, share: DWORD, security: Pointer, creation: DWORD, flags: DWORD, template: HANDLE): HANDLE;
function CreateMutexW(security: Pointer, initialOwner: BOOL, mutexName: CWideString): HANDLE;
function CreatePipe(ref readPipe: LongNatural, ref writePipe: LongNatural, ref attributes: SECURITY_ATTRIBUTES, size: DWORD): BOOL;
function CreateProcessW(application: CWideString, commandLine: CWideString, processSecurity: Pointer, threadSecurity: Pointer, inherit: BOOL, flags: DWORD, environment: Pointer, directory: Pointer, ref startup: STARTUPINFOW, ref process: PROCESS_INFORMATION): BOOL;
function CreateProcessW(application: Pointer, commandLine: CWideString, processSecurity: Pointer, threadSecurity: Pointer, inherit: BOOL, flags: DWORD, environment: Pointer, directory: Pointer, ref startup: STARTUPINFOW, ref process: PROCESS_INFORMATION): BOOL;
function CreateSemaphoreW(security: Pointer, initialCount: Integer, maximumCount: Integer, semaphoreName: CWideString): HANDLE;
function DeleteCriticalSection(ref section: CRITICAL_SECTION);
function DeleteFileW(path: CWideString): BOOL;
function EnterCriticalSection(ref section: CRITICAL_SECTION);
function ExitProcess(exitCode: UINT);
function ExpandEnvironmentStringsW(source: CWideString, target: CWideString, size: DWORD): DWORD;
function FileTimeToSystemTime(ref fileTime: FILETIME, ref systemTime: SYSTEMTIME): BOOL;
function FindClose(search: HANDLE): BOOL;
function FindFirstFileW(pattern: CWideString, ref findData: WIN32_FIND_DATAW): HANDLE;
function FindNextFileW(search: HANDLE, ref findData: WIN32_FIND_DATAW): BOOL;
function FlushFileBuffers(fileValue: HANDLE): BOOL;
function FormatMessageW(flags: DWORD, source: Pointer, messageId: DWORD, languageId: DWORD, buffer: CWideString, size: DWORD, arguments: Pointer): DWORD;
function FreeLibrary(library: HMODULE): BOOL;
function GetActiveProcessorCount(group: WORD): DWORD;
function GetCommandLineW(): Pointer;
function GetComputerNameW(buffer: CWideString, ref size: Natural): BOOL;
function GetConsoleCursorInfo(console: HANDLE, ref info: CONSOLE_CURSOR_INFO): BOOL;
function GetConsoleMode(console: HANDLE, ref mode: Natural): BOOL;
function GetConsoleOutputCP(): UINT;
function GetConsoleScreenBufferInfo(console: HANDLE, ref info: CONSOLE_SCREEN_BUFFER_INFO): BOOL;
function GetCurrentDirectoryW(size: DWORD, buffer: CWideString): DWORD;
function GetCurrentProcess(): HANDLE;
function GetCurrentProcessId(): Natural;
function GetCurrentThread(): HANDLE;
function GetCurrentThreadId(): Natural;
function GetDiskFreeSpaceExW(path: CWideString, ref available: LongNatural, ref total: LongNatural, ref free: LongNatural): BOOL;
function GetDriveTypeW(root: CWideString): UINT;
function GetEnvironmentVariableW(variable: CWideString, buffer: CWideString, size: DWORD): DWORD;
function GetExitCodeProcess(process: HANDLE, ref exitCode: Natural): BOOL;
function GetFileAttributesExW(path: CWideString, level: Integer, ref data: WIN32_FILE_ATTRIBUTE_DATA): BOOL;
function GetFileAttributesW(path: CWideString): DWORD;
function GetFileInformationByHandle(fileValue: HANDLE, ref info: BY_HANDLE_FILE_INFORMATION): BOOL;
function GetFileSize(fileValue: HANDLE, highSize: Pointer): DWORD;
function GetFileSizeEx(fileValue: HANDLE, ref size: LongInteger): BOOL;
function GetFileTime(fileValue: HANDLE, ref creation: FILETIME, ref access: FILETIME, ref written: FILETIME): BOOL;
function GetFullPathNameW(path: CWideString, size: DWORD, buffer: CWideString, filePart: Pointer): DWORD;
function GetLastError(): DWORD;
function GetLocalTime(ref systemTime: SYSTEMTIME);
function GetLogicalDrives(): DWORD;
function GetModuleFileNameW(moduleValue: HMODULE, buffer: CWideString, size: DWORD): DWORD;
function GetModuleHandleW(moduleValue: CWideString): HMODULE;
function GetModuleHandleW(moduleValue: Pointer): HMODULE;
function GetNativeSystemInfo(ref systemInfo: SYSTEM_INFO);
function GetProcAddress(library: HMODULE, procedure: CString): FARPROC;
function GetProcessHeap(): HANDLE;
function GetProcessId(process: HANDLE): Natural;
function GetStdHandle(which: DWORD): HANDLE;
function GetSystemDirectoryW(buffer: CWideString, size: UINT): UINT;
function GetSystemInfo(ref systemInfo: SYSTEM_INFO);
function GetSystemTime(ref systemTime: SYSTEMTIME);
function GetSystemTimeAsFileTime(ref fileTime: FILETIME);
function GetTempFileNameW(path: CWideString, prefix: CWideString, unique: UINT, buffer: CWideString): UINT;
function GetTempPathW(size: DWORD, buffer: CWideString): DWORD;
function GetTickCount64(): ULONGLONG;
function GetWindowsDirectoryW(buffer: CWideString, size: UINT): UINT;
function GlobalAlloc(flags: UINT, size: SIZE_T): Pointer;
function GlobalFree(memory: Pointer): Pointer;
function GlobalLock(memory: Pointer): Pointer;
function GlobalMemoryStatusEx(ref buffer: MEMORYSTATUSEX): BOOL;
function GlobalUnlock(memory: Pointer): BOOL;
function HeapAlloc(heap: HANDLE, flags: DWORD, size: SIZE_T): Pointer;
function HeapFree(heap: HANDLE, flags: DWORD, blockValue: Pointer): BOOL;
function InitializeCriticalSection(ref section: CRITICAL_SECTION);
function IsDebuggerPresent(): BOOL;
function IsInvalidHandle(Value: Pointer): Boolean;
function LeaveCriticalSection(ref section: CRITICAL_SECTION);
function LoadLibraryW(path: CWideString): HMODULE;
function LocalFree(memory: Pointer): Pointer;
function LockFile(fileValue: HANDLE, offsetLow: DWORD, offsetHigh: DWORD, lengthLow: DWORD, lengthHigh: DWORD): BOOL;
function MoveFileExW(source: CWideString, target: CWideString, flags: DWORD): BOOL;
function MultiByteToWideChar(codePage: UINT, flags: DWORD, source: Pointer, sourceLength: Integer, target: Pointer, targetLength: Integer): Integer;
function OpenProcess(access: DWORD, inherit: BOOL, processId: DWORD): HANDLE;
function OutputDebugStringW(text: CWideString);
function QueryPerformanceCounter(ref counter: LongInteger): BOOL;
function QueryPerformanceFrequency(ref frequency: LongInteger): BOOL;
function ReadConsoleW(console: HANDLE, buffer: Pointer, count: DWORD, ref read: Natural, control: Pointer): BOOL;
function ReadFile(fileValue: HANDLE, buffer: Pointer, count: DWORD, ref done: Natural, overlapped: Pointer): BOOL;
function ReleaseMutex(mutex: HANDLE): BOOL;
function ReleaseSemaphore(semaphore: HANDLE, releaseCount: Integer, ref previousCount: Integer): BOOL;
function RemoveDirectoryW(path: CWideString): BOOL;
function ResetEvent(event_: HANDLE): BOOL;
function SetConsoleCP(codePage: UINT): BOOL;
function SetConsoleCursorInfo(console: HANDLE, ref info: CONSOLE_CURSOR_INFO): BOOL;
function SetConsoleCursorPosition(console: HANDLE, position: COORD): BOOL;
function SetConsoleMode(console: HANDLE, mode: DWORD): BOOL;
function SetConsoleOutputCP(codePage: UINT): BOOL;
function SetConsoleTextAttribute(console: HANDLE, attributes: WORD): BOOL;
function SetConsoleTitleW(title: CWideString): BOOL;
function SetCurrentDirectoryW(path: CWideString): BOOL;
function SetEndOfFile(fileValue: HANDLE): BOOL;
function SetEnvironmentVariableW(variable: CWideString, content: CWideString): BOOL;
function SetEnvironmentVariableW(variable: CWideString, content: Pointer): BOOL;
function SetEvent(event_: HANDLE): BOOL;
function SetFileAttributesW(path: CWideString, attributes: DWORD): BOOL;
function SetFilePointerEx(fileValue: HANDLE, distance: LongInteger, ref position: LongInteger, origin: DWORD): BOOL;
function SetLastError(code: DWORD);
function Sleep(milliseconds: DWORD);
function SystemTimeToFileTime(ref systemTime: SYSTEMTIME, ref fileTime: FILETIME): BOOL;
function TerminateProcess(process: HANDLE, exitCode: UINT): BOOL;
function UnlockFile(fileValue: HANDLE, offsetLow: DWORD, offsetHigh: DWORD, lengthLow: DWORD, lengthHigh: DWORD): BOOL;
function VirtualAlloc(address: Pointer, size: SIZE_T, allocationType: DWORD, protect: DWORD): Pointer;
function VirtualFree(address: Pointer, size: SIZE_T, freeType: DWORD): BOOL;
function VirtualQuery(address: Pointer, ref info: MEMORY_BASIC_INFORMATION, length_: SIZE_T): SIZE_T;
function WaitForSingleObject(objectValue: HANDLE, milliseconds: DWORD): DWORD;
function WideCharToMultiByte(codePage: UINT, flags: DWORD, source: CWideString, sourceLength: Integer, target: Pointer, targetLength: Integer, defaultChar: Pointer, usedDefault: Pointer): Integer;
function WriteConsoleW(console: HANDLE, text: CWideString, count: DWORD, ref written: Natural, reserved: Pointer): BOOL;
function WriteFile(fileValue: HANDLE, buffer: Pointer, count: DWORD, ref done: Natural, overlapped: Pointer): BOOL;
```

### `Windows.User32`

Windows, messages, input and the clipboard.

**Constants:** `MB_OK`, `MB_OKCANCEL`, `MB_YESNOCANCEL`, `MB_YESNO`, `MB_ICONERROR`, `MB_ICONQUESTION`, `MB_ICONWARNING`, `MB_ICONINFORMATION`, `IDOK`, `IDCANCEL`, `IDYES`, `IDNO`, `SW_HIDE`, `SW_NORMAL`, `SW_MINIMIZE`, `SW_RESTORE`, `SW_SHOW`, `SM_CXSCREEN`, `SM_CYSCREEN`, `SM_CMONITORS`, `WM_CLOSE`, `WM_SETTEXT`, `WM_GETTEXT`, `CF_UNICODETEXT`.

```topaz
function BeginPaint(window: HWND, ref paint: PAINTSTRUCT): HDC;
function ClientToScreen(window: HWND, ref point: POINT): BOOL;
function CloseClipboard(): BOOL;
function CreateWindowExW(exStyle: DWORD, className: CWideString, title: CWideString, style: DWORD, x: Integer, y: Integer, width: Integer, height: Integer, parent: Pointer, menu: Pointer, instance: Pointer, parameter: Pointer): HWND;
function DefWindowProcW(window: HWND, message_: UINT, wParam: WPARAM, lParam: LPARAM): LRESULT;
function DestroyWindow(window: HWND): BOOL;
function DispatchMessageW(ref message_: MSG): LRESULT;
function EmptyClipboard(): BOOL;
function EndPaint(window: HWND, ref paint: PAINTSTRUCT): BOOL;
function EnumWindows(callback: Pointer, parameter: LPARAM): BOOL;
function FillRect(context: HDC, ref rect: RECT, brush: HBRUSH): Integer;
function FindWindowW(className: CWideString, title: CWideString): HWND;
function FindWindowW(className: CWideString, title: Pointer): HWND;
function FindWindowW(className: Pointer, title: CWideString): HWND;
function GetAsyncKeyState(virtualKey: Integer): SmallInteger;
function GetClassNameW(window: HWND, buffer: CWideString, capacity: Integer): Integer;
function GetClientRect(window: HWND, ref rect: RECT): BOOL;
function GetClipboardData(format: UINT): Pointer;
function GetCursorPos(ref point: POINT): BOOL;
function GetDC(window: HWND): HDC;
function GetDC(window: Pointer): HDC;
function GetDesktopWindow(): HWND;
function GetDpiForSystem(): UINT;
function GetForegroundWindow(): HWND;
function GetKeyState(virtualKey: Integer): SmallInteger;
function GetMessageW(ref message_: MSG, window: Pointer, first: UINT, last: UINT): BOOL;
function GetMonitorInfoW(monitor: HMONITOR, ref info: MONITORINFO): BOOL;
function GetSystemMetrics(index: Integer): Integer;
function GetWindowRect(window: HWND, ref rect: RECT): BOOL;
function GetWindowTextLengthW(window: HWND): Integer;
function GetWindowTextW(window: HWND, buffer: CWideString, capacity: Integer): Integer;
function GetWindowThreadProcessId(window: HWND, ref processId: Natural): DWORD;
function IsClipboardFormatAvailable(format: UINT): BOOL;
function IsWindow(window: HWND): BOOL;
function IsWindowVisible(window: HWND): BOOL;
function MessageBeep(kind: UINT): BOOL;
function MessageBoxW(window: HWND, text: CWideString, caption: CWideString, flags: UINT): Integer;
function MessageBoxW(window: Pointer, text: CWideString, caption: CWideString, flags: UINT): Integer;
function MonitorFromWindow(window: HWND, flags: DWORD): HMONITOR;
function MoveWindow(window: HWND, x: Integer, y: Integer, width: Integer, height: Integer, repaint: BOOL): BOOL;
function OpenClipboard(owner: Pointer): BOOL;
function PeekMessageW(ref message_: MSG, window: Pointer, first: UINT, last: UINT, remove_: UINT): BOOL;
function PostMessageW(window: HWND, message_: UINT, wParam: WPARAM, lParam: LPARAM): BOOL;
function PostQuitMessage(exitCode: Integer);
function PtInRect(ref rect: RECT, point: POINT): BOOL;
function RegisterClassExW(ref windowClass: WNDCLASSEXW): ATOM;
function ReleaseDC(window: Pointer, context: HDC): Integer;
function ScreenToClient(window: HWND, ref point: POINT): BOOL;
function SendMessageW(window: HWND, message_: UINT, wParam: WPARAM, lParam: LPARAM): LRESULT;
function SetClipboardData(format: UINT, memory: Pointer): Pointer;
function SetCursorPos(x: Integer, y: Integer): BOOL;
function SetForegroundWindow(window: HWND): BOOL;
function SetRect(ref rect: RECT, left: Integer, top: Integer, right: Integer, bottom: Integer): BOOL;
function SetWindowTextW(window: HWND, text: CWideString): BOOL;
function ShowWindow(window: HWND, command: Integer): BOOL;
function TranslateMessage(ref message_: MSG): BOOL;
```

### `Windows.Gdi32`

Device contexts, brushes, fonts and drawing.

**Constants:** `SRCCOPY`, `TRANSPARENT`, `OPAQUE`, `PS_SOLID`, `HORZRES`, `VERTRES`, `LOGPIXELSX`, `LOGPIXELSY`.

```topaz
function BitBlt(target: HDC, x: Integer, y: Integer, width: Integer, height: Integer, source: HDC, sourceX: Integer, sourceY: Integer, operation: DWORD): BOOL;
function CreateCompatibleBitmap(context: HDC, width: Integer, height: Integer): HBITMAP;
function CreateCompatibleDC(context: HDC): HDC;
function CreateFontIndirectW(ref font: LOGFONTW): HFONT;
function CreatePen(style: Integer, width: Integer, color: COLORREF): HPEN;
function CreateSolidBrush(color: COLORREF): HBRUSH;
function DeleteDC(context: HDC): BOOL;
function DeleteObject(objectValue: HGDIOBJ): BOOL;
function Ellipse(context: HDC, left: Integer, top: Integer, right: Integer, bottom: Integer): BOOL;
function GetDeviceCaps(context: HDC, index: Integer): Integer;
function GetPixel(context: HDC, x: Integer, y: Integer): COLORREF;
function GetStockObject(index: Integer): HGDIOBJ;
function GetTextExtentPoint32W(context: HDC, text: CWideString, length_: Integer, ref size: SIZE_STRUCT): BOOL;
function LineTo(context: HDC, x: Integer, y: Integer): BOOL;
function MoveToEx(context: HDC, x: Integer, y: Integer, previous: Pointer): BOOL;
function Rectangle(context: HDC, left: Integer, top: Integer, right: Integer, bottom: Integer): BOOL;
function SelectObject(context: HDC, objectValue: HGDIOBJ): HGDIOBJ;
function SetBkColor(context: HDC, color: COLORREF): COLORREF;
function SetBkMode(context: HDC, mode: Integer): Integer;
function SetPixel(context: HDC, x: Integer, y: Integer, color: COLORREF): COLORREF;
function SetTextColor(context: HDC, color: COLORREF): COLORREF;
function TextOutW(context: HDC, x: Integer, y: Integer, text: CWideString, length: Integer): BOOL;
```

### `Windows.Advapi32`

The registry and user information.

**Constants:** `KEY_READ`, `KEY_WRITE`, `REG_SZ`, `REG_EXPAND_SZ`, `REG_BINARY`, `REG_DWORD`, `REG_QWORD`, `RRF_RT_REG_SZ`, `RRF_RT_REG_DWORD`.

| Topaz helper | Description |
|---|---|
| `HKEY_CLASSES_ROOT(): Pointer` | A predefined registry root. The other roots below are functions as well. |

```topaz
function GetUserNameW(buffer: CWideString, ref size: Natural): BOOL;
function HKEY_CURRENT_USER(): Pointer;
function HKEY_LOCAL_MACHINE(): Pointer;
function RegCloseKey(key: HKEY): LSTATUS;
function RegCreateKeyExW(key: HKEY, subKey: CWideString, reserved: DWORD, className: Pointer, options: DWORD, access: DWORD, security: Pointer, result_: Pointer, disposition: Pointer): LSTATUS;
function RegDeleteKeyW(key: HKEY, subKey: CWideString): LSTATUS;
function RegDeleteValueW(key: HKEY, valueName: CWideString): LSTATUS;
function RegEnumKeyExW(key: HKEY, index: DWORD, keyName: CWideString, ref length: Natural, reserved: Pointer, className: Pointer, classLength: Pointer, lastWrite: Pointer): LSTATUS;
function RegGetValueW(key: HKEY, subKey: CWideString, valueName: CWideString, flags: DWORD, kind: Pointer, data: Pointer, ref size: Natural): LSTATUS;
function RegOpenKeyExW(key: HKEY, subKey: CWideString, options: DWORD, access: DWORD, result_: Pointer): LSTATUS;
function RegQueryValueExW(key: HKEY, valueName: CWideString, reserved: Pointer, ref kind: Natural, data: Pointer, ref size: Natural): LSTATUS;
function RegSetValueExW(key: HKEY, valueName: CWideString, reserved: DWORD, kind: DWORD, data: Pointer, size: DWORD): LSTATUS;
```

### `Windows.Shell32`

Opening files and shell folders.

```topaz
function CommandLineToArgvW(commandLine: Pointer, ref count: Integer): Pointer;
function IsUserAnAdmin(): BOOL;
function ShellExecuteW(window: Pointer, operation: CWideString, file_: CWideString, parameters: Pointer, directory: Pointer, show: Integer): Pointer;
function SHGetFolderPathW(window: Pointer, folder: Integer, token: Pointer, flags: DWORD, path: CWideString): Integer;
```

### `Windows.Ws2_32`

Winsock networking.

**Constants:** `AF_INET`, `AF_INET6`, `SOCK_STREAM`, `SOCK_DGRAM`, `IPPROTO_TCP`, `IPPROTO_UDP`, `SOMAXCONN`, `SD_BOTH`.

```topaz
function accept(sock: SOCKET, address: Pointer, length: Pointer): SOCKET;
function bind(sock: SOCKET, address: Pointer, length: Integer): Integer;
function bind(sock: SOCKET, ref address: sockaddr_in, length: Integer): Integer;
function closesocket(sock: SOCKET): Integer;
function connect(sock: SOCKET, address: Pointer, length: Integer): Integer;
function connect(sock: SOCKET, ref address: sockaddr_in, length: Integer): Integer;
function gethostname(buffer: Pointer, length: Integer): Integer;
function htonl(value_: Natural): Natural;
function htons(value_: SmallNatural): SmallNatural;
function inet_addr(address: CString): Natural;
function listen(sock: SOCKET, backlog: Integer): Integer;
function ntohl(value_: Natural): Natural;
function ntohs(value_: SmallNatural): SmallNatural;
function recv(sock: SOCKET, buffer: Pointer, length: Integer, flags: Integer): Integer;
function send(sock: SOCKET, buffer: Pointer, length: Integer, flags: Integer): Integer;
function shutdown(sock: SOCKET, how: Integer): Integer;
function socket(family: Integer, kind: Integer, protocol: Integer): SOCKET;
function WSACleanup(): Integer;
function WSAGetLastError(): Integer;
function WSAStartup(version: WORD, data: Pointer): Integer;
```

### `Windows.Files`

A file handle wrapper that closes the handle for you.

**`FileStream` component.** Owns a Win32 file handle. Call Close in a finally block. Closing twice is allowed.

| Member | Description |
|---|---|
| `Attach(AHandle: Pointer)` | Takes ownership of an open handle. |
| `NativeHandle(): Pointer` | Returns the handle for use in other calls. |
| `WriteText(Text: String): Integer` | Writes the UTF-8 bytes of Text and returns how many were written. |
| `ReadText(ABytes: Integer): String` | Reads up to ABytes bytes as UTF-8 text. The result ends at the first zero byte. |
| `Seek(Distance: LongInteger, Origin: Natural): LongInteger` | Moves the file position and returns the new one. |
| `Size(): LongInteger` | Returns the file size in bytes. |
| `Close(): Boolean` | Closes the handle. |
| `property IsOpen: Boolean` | Reports whether the handle is open. |

| Topaz helper | Description |
|---|---|
| `OpenRead(Path: String): FileStream` | Opens an existing file for reading. Raises on failure. |
| `OpenWrite(Path: String): FileStream` | Creates or truncates a file for reading and writing. Raises on failure. |

```topaz
function Exists(Path: String): Boolean;
function IsDirectory(Path: String): Boolean;
function OpenWith(Path: String, Access: Natural, Creation: Natural): FileStream;
```

### `Windows.SystemApi`

Topaz functions that wrap common system queries.

| Topaz helper | Description |
|---|---|
| `FromWide(Units: Array of SmallNatural): String` | The text of a zero-terminated wide character field such as cFileName. |
| `ProcessorCount(): Integer` | Logical processors in all processor groups. |
| `TotalPhysicalMemory(): LongNatural` | Installed physical memory in bytes. |
| `AvailablePhysicalMemory(): LongNatural` | Currently available physical memory in bytes. |
| `Environment(Name: String, ADefault: String := ''): String` | Unicode value of an environment variable, or ADefault when it is not set. |
| `SetEnvironment(Name: String, Value: String): Boolean` | Sets a variable of the current process. Returns False when Windows rejects it. |
| `TempDirectory(): String` | Temporary directory, ending with a backslash. |

```topaz
function ComputerName(): String;
function MemoryStatus(): MEMORYSTATUSEX;
function UserName(): String;
function VariableExists(Name: String): Boolean;
```

### `Windows.Types`

C type names, handle types and structures.

**Types:** `BOOL`, `BYTE`, `WORD`, `DWORD`, `QWORD`, `INT`, `UINT`, `LONG`, `ULONG`, `SHORT`, `USHORT`, `WCHAR`, `FLOAT`, `LONGLONG`, `ULONGLONG`, `DWORD64`, `SIZE_T`, `SSIZE_T`, `ULONG_PTR`, `LONG_PTR`, `UINT_PTR`, `INT_PTR`, `DWORD_PTR`, `WPARAM`, `LPARAM`, `LRESULT`, `HRESULT`, `LSTATUS`, `NTSTATUS`, `COLORREF`, `ATOM`, `LANGID`, `LCID`, `REGSAM`, `ACCESS_MASK`, `SOCKET`, `HANDLE`, `HWND`, `HDC`, `HMODULE`, `HINSTANCE`, `HKEY`, `HGDIOBJ`, `HBRUSH`, `HPEN`, `HFONT`, `HBITMAP`, `HICON`, `HCURSOR`, `HMENU`, `HRGN`, `HPALETTE`, `HMONITOR`, `HGLOBAL`, `HLOCAL`, `HRSRC`, `HHOOK`, `HACCEL`, `HDESK`, `HWINSTA`, `HKL`, `HGLRC`, `HDROP`, `HCERTSTORE`, `SC_HANDLE`, `PVOID`, `LPVOID`, `LPCVOID`, `LPBYTE`, `LPDWORD`, `FARPROC`, `WNDPROC`, `LPTHREAD_START_ROUTINE`, `WNDENUMPROC`, `POINT`, `SIZE_STRUCT`, `RECT`, `FILETIME`, `SYSTEMTIME`, `SYSTEM_INFO`, `MEMORYSTATUSEX`, `MEMORY_BASIC_INFORMATION`, `SECURITY_ATTRIBUTES`, `OVERLAPPED`, `GUID`, `CRITICAL_SECTION`, `PROCESS_INFORMATION`, `STARTUPINFOW`, `WIN32_FIND_DATAW`, `WIN32_FILE_ATTRIBUTE_DATA`, `BY_HANDLE_FILE_INFORMATION`, `COORD`, `SMALL_RECT`, `CONSOLE_SCREEN_BUFFER_INFO`, `CONSOLE_CURSOR_INFO`, `MSG`, `PAINTSTRUCT`, `WNDCLASSEXW`, `MONITORINFO`, `BITMAPINFOHEADER`, `LOGFONTW`, `sockaddr_in`.
