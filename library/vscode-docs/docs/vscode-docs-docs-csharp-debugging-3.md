---
title: "Debugging: User settings (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/csharp/debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Debugging: User settings (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-debugging-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-debugging-4.md
---

# Debugging

> Source: https://code.visualstudio.com/docs/csharp/debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Debugging: User settings (cont. 2).

## User settings (cont. 2)

* csharp.debug.logging.diagnosticsLog - Various settings used to diagnose issues with the debugger.
* csharp.debug.logging.browserStdOut - Flag to determine if stdout text from the launching the web browser should be logged to the output window. This option defaults to true.
* csharp.debug.logging.elapsedTiming - If true, engine logging includes adapterElapsedTime and engineElapsedTime properties to indicate the amount of time, in microseconds, that a request took. This option defaults to false.
* csharp.debug.logging.threadExit - Controls if a message is logged when a thread in the target process exits. This option defaults to false.
* csharp.debug.logging.processExit - Controls if a message is logged when the target process exits, or debugging is stopped. This option defaults to true.
* csharp.debug.suppressJITOptimizations - If true, when an optimized module (.dll compiled in the Release configuration) loads in the target process, the debugger asks the Just-In-Time compiler to generate code with optimizations disabled. [More information](https://code.visualstudio.com/docs/csharp/debugger-settings.md#suppress-jit-optimizations)
* csharp.debug.symbolOptions.searchPaths - Array of symbol server URLs (example: http://MyExampleSymbolServer) or directories (example: /build/symbols) to search for .pdb files. These directories will be searched in addition to the default locations next to the module and the path where the pdb was originally dropped to.
* csharp.debug.symbolOptions.searchMicrosoftSymbolServer - If true the Microsoft Symbol server (https://msdl.microsoft.com/download/symbols) is added to the symbols search path. If unspecified, this option defaults to false.
* csharp.debug.symbolOptions.searchNuGetOrgSymbolServer - If true the NuGet.org symbol server (https://symbols.nuget.org/download/symbols) is added to the symbols search path. If unspecified, this option defaults to false.

## User settings (cont. 3)

* csharp.debug.symbolOptions.cachePath - Directory where symbols downloaded from symbol servers should be cached. If unspecified, on Windows the debugger defaults to %TEMP%\\SymbolCache, and on Linux and macOS the debugger defaults to ~/.dotnet/symbolcache.
* csharp.debug.symbolOptions.moduleFilter.mode - Controls which of the two basic operating modes the module filter operates in.
  * loadAllButExcluded - Load symbols for all modules unless the module is in the excludedModules array.
  * loadOnlyIncluded - Do not attempt to load symbols for ANY module unless it is in the includedModules array, or it is included through the includeSymbolsNextToModules setting.
* csharp.debug.symbolOptions.moduleFilter.excludedModules - Array of modules that the debugger should NOT load symbols for. Wildcards (example: MyCompany.*.dll) are supported. This property is ignored unless mode is set to loadAllButExcluded.
* csharp.debug.symbolOptions.moduleFilter.includedModules - Array of modules that the debugger should load symbols for. Wildcards (example: MyCompany.*.dll) are supported. This property is ignored unless mode is set to loadOnlyIncluded.
* csharp.debug.symbolOptions.moduleFilter.includeSymbolsNextToModules - If true, for any module NOT in the includedModules array, the debugger will still check next to the module itself and the launching executable, but it will not check paths on the symbol search list. This option defaults to true.
This property is ignored unless mode is set to loadOnlyIncluded
* csharp.debug.allowFastEvaluate - When true (the default state), the debugger will attempt faster evaluation by simulating execution of simple properties and methods.
* csharp.experimental.debug.hotReload - When true, the debugger will enable applying changes while debugging if the target application supports hot reload.
* csharp.debug.hotReloadOnSave - When true (the default state), the debugger will automatically apply code changes when the file is saved.
