---
title: "Swift in Visual Studio Code: Test Explorer"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/swift.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Swift in Visual Studio Code: Test Explorer."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-swift.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-swift-2.md
---

# Swift in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/swift.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Swift in Visual Studio Code: Test Explorer.

## Test Explorer

Visual Studio Code provides a Test Explorer view in the left sidebar which can
be used:

- To navigate to tests
- To run tests
- To Debug tests

The Swift extension supports [XCTest](https://developer.apple.com/documentation/xctest) as well as
[Swift Testing](https://swiftpackageindex.com/swiftlang/swift-testing).
As you write tests they are automatically added to the Test Explorer.

For optional AI assistance, [add and review tests with an agent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md). Provide the expected behavior and reuse your project's XCTest or Swift Testing conventions, then run the tests and review the assertions.

Inline test errors

To debug a test:

1. Set a breakpoint
2. Run the test, suite, or entire test target with the Debug Test profile.

The Run Test with Coverage profile instruments the code under test and opens a
code coverage report when the test run completes. As you browse covered files,
line numbers that were executed during a test appear green, and those that were
missed appear red. Hovering over a line number shows how many times covered
lines were executed. Line execution counts can be shown or hidden using the
Test: Show Inline Coverage command.

Swift Testing tests annotated with
[tags](https://swiftpackageindex.com/swiftlang/swift-testing/6.2.0/documentation/testing/addingtags)
can be filtered in the Test Explorer using @TestTarget:tagName. You can then
run or debug the filtered list of tests.

> [!IMPORTANT]
> The Swift VS Code extension does not support running Swift Testing tests in Swift 5.10 or earlier.

## Advanced toolchain selection

The Swift extension automatically detects your installed Swift toolchain.
However, it also provides a command called Swift: Select Toolchain... which
can be used to select between toolchains if you have multiple installed.

> [!IMPORTANT]
> This is an advanced feature used to configure VS Code with a toolchain other
> than the default on your machine. It is recommended to use xcode-select on
> macOS or swiftly on Linux to switch between toolchains globally.

You may be prompted to select where to configure this new path. Your options are
to:

- Save it in User Settings
- Save it in Workspace Settings

Keep in mind that Workspace Settings take precedence over User Settings:

Settings selection

The Swift extension will then prompt you to reload the extension in order to
pick up the new toolchain. You must do so, otherwise the extension will not
function correctly:

Reload VS Code warning
