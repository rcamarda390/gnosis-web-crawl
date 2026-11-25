---
title: "Configure C/C++ debugging: miDebuggerServerAddress"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/launch-json-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Configure C/C++ debugging: miDebuggerServerAddress."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-launch-json-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-launch-json-reference-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-launch-json-reference-4.md
---

# Configure C/C++ debugging

> Source: https://code.visualstudio.com/docs/cpp/launch-json-reference.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Configure C/C++ debugging: miDebuggerServerAddress.

## miDebuggerServerAddress

Network address of the debugger server (for example, gdbserver) to connect to for remote debugging (example: localhost:1234).

## debugServerPath

Full path to debug server to launch.

## debugServerArgs

Arguments for the debugger server.

## serverStarted

Server-started pattern to look for in the debug server output. Regular expressions are supported.

## filterStdout

If set to true, search stdout stream for server-started pattern and log stdout to debug output. Default value is true.

## filterStderr

If set to true, search stderr stream for server-started pattern and log stderr to debug output. Default value is false.

## serverLaunchTimeout

Time in milliseconds, for the debugger to wait for the debugServer to start up. Default is 10000.

## pipeTransport

For information about attaching to a remote process, such as debugging a process in a Docker container, see the [Pipe transport](https://code.visualstudio.com/docs/cpp/pipe-transport.md) settings article.

## hardwareBreakpoints

If provided, this explicitly controls hardware breakpoint behavior for remote targets. If require is set to true, always use hardware breakpoints. Default value is false. limit is an optional limit on the number of available hardware breakpoints to use which is only enforced when require is true and limit is greater than 0. Defaults value is 0. Example: `"hardwareBreakpoints": { require: true, limit: 6 }`.

## debuginfod

Controls GDB's [debuginfod](https://sourceware.org/elfutils/Debuginfod.html) behavior for downloading debug symbols from debuginfod servers. This is useful on Linux systems where debuginfod is configured (such as Ubuntu, Fedora, or Arch Linux).

- enabled: If true, GDB's debuginfod support is enabled, allowing it to download debug symbols automatically. Default is false, which prevents GDB from contacting debuginfod servers that might be unreachable and cause GDB to hang on launch.
- timeout: The timeout in seconds for debuginfod server requests. Default is 30. Set to 0 to use GDB/libdebuginfod defaults with no override.

Example:

```json
{
   ...
   "debuginfod": {
      "enabled": true,
      "timeout": 10
   }
}
```

## Additional properties

### processId

Defaults to ${command:pickProcess} which will display a list of available processes the debugger can attach to. We recommend that you leave this default, but the property can be explicitly set to a specific process ID for the debugger to attach to.

### request

Indicates whether the configuration section is intended to launch the program or attach to an already running instance.

### targetArchitecture

Deprecated This option is no longer needed as the target architecture is automatically detected.

### type

Indicates the underlying debugger being used. Must be cppvsdbg when using the Visual Studio Windows debugger, and cppdbg when using GDB or LLDB. This is automatically set to the correct value when the
launch.json file is created.

### sourceFileMap

This allows mapping of the compile-time paths for source to local source locations. It is an object of key/value pairs and will resolve the first string-matched path. (example: "sourceFileMap": { "/mnt/c": "c:\\" } will map any path returned by the debugger that begins with /mnt/c and convert it to c:\\. You can have multiple mappings in the object but they will be handled in the order provided.)

## Environment variable definitions file

An environment variable definitions file is a simple text file containing key-value pairs in the form of environment_variable=value, with # used for comments. Multiline values are not supported.

The cppvsdbg debugger configuration also contains an envFile property that allows you to easily set variables for debugging purposes.

For example:

project.env file:

```bash
# project.env

# Example environment with key as 'MYENVRIONMENTPATH' and value as C:\\Users\\USERNAME\\Project
MYENVRIONMENTPATH=C:\\Users\\USERNAME\\Project

# Variables with spaces
SPACED_OUT_PATH="C:\\This Has Spaces\\Project"
```
