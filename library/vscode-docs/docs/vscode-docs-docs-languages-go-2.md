---
title: "Go in Visual Studio Code: Formatting"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/go.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Go in Visual Studio Code: Formatting."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-go.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-go-3.md
---

# Go in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/go.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Go in Visual Studio Code: Formatting.

## Formatting

You can format your Go file using kb(editor.action.formatDocument) or by running the Format Document command from the Command Palette or the context menu in the editor.

By default, formatting is run when you save your Go file. You can disable this behavior by setting setting(editor.formatOnSave) to false for the [go] language identifier. You can change this using your JSON setting files.

```json
"[go]": {
        "editor.formatOnSave": false
}
```

When you have multiple formatters activated for Go files, you can select the Go extension as the default formatter.

```json
"[go]": {
    "editor.defaultFormatter": "golang.go"
}
```

Formatting is provided by gopls. If you want gofumpt-style formatting, you can configure gopls to use gofumpt.

```json
"gopls": {
    "formatting.gofumpt": true
}
```

## Test

The VS Code [Test UI](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-testing.md) and editor [CodeLens](https://code.visualstudio.com/blogs/2017/02/12/code-lens-roundup) elements allow users to easily run tests, benchmarks, profiles for a given function, file, package, or workspace.

Alternatively, the same functionality is available through a set of commands:

* [Go: Test Function At Cursor](https://github.com/golang/vscode-go/wiki/commands#go-test-function-at-cursor)
* [Go: Test File](https://github.com/golang/vscode-go/wiki/commands#go-test-file)
* [Go: Test Package](https://github.com/golang/vscode-go/wiki/commands#go-test-package)
* [Go: Test All Packages in Workspace](https://github.com/golang/vscode-go/wiki/commands#go-test-all-packages-in-workspace)

There are many test-related commands that you can explore by typing "Go: test" in the Command Palette.

Test Commands

The first three above can be used to generate test skeletons for the functions in the current package, file, or at the cursor using gotests. The last few can be used to run tests in the current package, file, or at the cursor using go test. There is also a command for getting test coverage.

You can configure the extension to run tests and compute test coverage using:

* go.testOnSave
* go.coverOnSave
* go.testFlags

For optional AI help, [add behavior-focused tests and review their assertions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md). Reuse the package's existing test helpers and go test command rather than introducing another test runner.

## Import packages

The extension organizes imports, and removes unused imports by default. For different behavior, you can override per-language default settings following [these instructions](https://github.com/golang/vscode-go/wiki/advanced#formatting-code-and-organizing-imports).

Run the command Go: Add Import to get a list of packages that can be imported to your Go file. Choose one and it will get added in the import block of your Go file.

## Refactoring

Select the area for refactoring (for example variable, function body, etc.). Click on the Code Action light bulb icon that appears in the selected area, or select Refactoring... or Rename Symbol (kb(editor.action.rename)) from the VS Code context menu.

## Debugging

The Go extension lets you debug Go code by utilizing the [Delve](https://github.com/go-delve/delve) debugger.

Read [Debug Go programs in VS Code](https://github.com/golang/vscode-go/wiki/debugging) for setup steps, supported features, configurations, information on remote debugging and a troubleshooting guide. For general debugging features such as inspecting variables, setting breakpoints, and other activities that aren't language-dependent, review [VS Code debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md).

Some features unique to Go are:

* Local & remote debugging
* Data inspection using [Delve's expression syntax](https://github.com/go-delve/delve/blob/master/Documentation/cli/expr.md)
* Dynamic configuration change and inspection options with [dlv command](https://github.com/golang/vscode-go/wiki/debugging#dlv-command-from-debug-console) from DEBUG CONSOLE
* Ability to hide/show system goroutines (use hideSystemGoroutines configuration)
* Disassembly view support (right-click your source code and select Open Disassembly View)
* Experimental function call, core inspection, Mozilla rr support
