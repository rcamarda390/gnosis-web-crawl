---
title: "Debugging: User settings (cont. 4)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/csharp/debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Debugging: User settings (cont. 4)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-debugging-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-debugging-5.md
---

# Debugging

> Source: https://code.visualstudio.com/docs/csharp/debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Debugging: User settings (cont. 4).

## User settings (cont. 4)

* csharp.debug.hotReloadVerbosity - Controls the logging verbosity for the C# Hot Reload Output window. It can be set from minimal (default), detailed or diagnostic. It is recommended to increase the verbosity level if hot reload starts behaving unexpectedly.
* csharp.debug.terminateChildProcesses - When the debug session ends, if this is set to true, the debugger will terminate the debuggee and all child processes it spawned. If set to false, only the debuggee itself is terminated and child processes are left running. This option defaults to false.
  - On Windows, child processes are tracked using a Job Object. Processes that need to outlive the debug session can opt out by passing the CREATE_BREAKAWAY_FROM_JOB flag when calling CreateProcess.,

## Breakpoints

The C# Debugger supports various breakpoints, such as source line breakpoints, conditional breakpoints, and logpoints.

## Breakpoint - Conditional breakpoint

With the help of expression evaluation, the debugger also supports conditional breakpoint. You can set your breakpoint to break when expression evaluates to true.

Conditional Breakpoints

## Breakpoint - Function Breakpoint

The debugger also supports functional breakpoints. You can set your breakpoint to break on the specific function by clicking on the + in the Breakpoints section of the Debug pane.

Function Breakpoints

## Breakpoint - Logpoints

Logpoints (also known as Tracepoints in Visual Studio) allow you to send output to Debug Console without editing code. They're different from breakpoints because they don't stop the execution flow of your application.

To add a Logpoint, right-click in the far-left margin next to a line of code. Select Add Logpoint and type the message you want to log. Any expression between curly braces ('{' and '}') will be evaluated when the Logpoint is hit.

The following tokens are also supported in the log message:

| Token         | Description     |  Example Output |
|--------------|-----------|-----------|
| $FILEPOS | Current source file location | C:\sources\repos\Project\Program.cs:4 |
| $FUNCTION | Current function name | Program.&lt;Main&gt;$ |
| $ADDRESS |  Current instruction | 0x00007FFF83A54001 |
| $TID | Thread ID | 20668 |
| $PID | Process ID | 10028 |
| $TNAME | Thread name | &lt;No Thread Name&gt; |
| $PNAME | Process name | C:\sources\repos\Project\bin\Debug\net7.0\console.exe |
| $CALLER |  Calling function name | void console.dll!Program.Foo() |
| $CALLSTACK | Call stack | void console.dll!Program.Bar() <br>void console.dll!Program.Foo()<br>void console.dll!Program.&lt;Main&gt;$(string[] args) <br> [External Code] |
| $TICK | Tick count (from Windows GetTickCount) | 28194046  |
| $HITCOUNT | Number of times this breakpoint has been hit | 5 |

LogMessage Breakpoint

## Breakpoint - Triggered breakpoints

A triggered breakpoint is a breakpoint that is automatically enabled once another breakpoint is hit. They can be very useful when diagnosing failure cases in code that happen only after a certain precondition.

Triggered breakpoints can be set by right-clicking on the glyph margin, selecting Add Triggered Breakpoint, and then choosing which other breakpoint enables the breakpoint.

<video src="../debugtest/images/debugging/debug-triggered-breakpoint.mp4" autoplay loop controls muted></video>
