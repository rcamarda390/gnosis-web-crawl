---
title: "Testing Java with Visual Studio Code: Generate tests"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/java/java-testing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Testing Java with Visual Studio Code: Generate tests."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-testing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-testing-2.md
---

# Testing Java with Visual Studio Code

> Source: https://code.visualstudio.com/docs/java/java-testing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Testing Java with Visual Studio Code: Generate tests.

## Generate tests

The extension provides features to help you scaffold test cases. You can find the entry in the editor context menu. Select Source Action... and then choose Generate Tests....

If you trigger this source action from your main source code (test subject), you will be asked the test class's fully qualified name and the methods you want to test. The extension will then generate the test code for you:

<video src="images/java-testing/generate-tests-from-main.mp4" autoplay loop muted playsinline controls title="Generate tests">
</video>

If you trigger the source action from your test source code, you will be asked which kinds of test methods you want to add. Including the lifecycle methods and the test method:

<video src="images/java-testing/generate-tests-from-test.mp4" autoplay loop muted playsinline controls title="Generate tests from test">
</video>

For optional AI help beyond scaffolding, [add and review tests with an agent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md) using your project's JUnit or TestNG framework. Provide the expected behavior so the agent can propose meaningful cases and assertions, not only test structure.

## Test navigation

The extension provides features to help you navigate between your tests and test subjects. If your source code is contained in src/main/java or src/test/java, you can find the entry named Go to Test or Go to Test Subject in the editor context menu:

<video src="images/java-testing/test-navigation.mp4" autoplay loop muted playsinline controls title="Test navigation">
</video>

You can also find the command in the Command Palette (kb(workbench.action.showCommands)) by searching for Java: Go to Test.

## VS Code testing commands

There are other testing commands (for example, Run Tests in Current File) that can be found by searching for 'Test:' in the Command Palette (kb(workbench.action.showCommands)).

Testing commands in the Command Palette

## VS Code testing settings

There are VS Code settings specific to testing that can be found by searching for 'testing' in the Settings editor (kb(workbench.action.openSettings)).

Testing settings in the Settings editor

## FAQ

If you meet any problem when using the extension, you can review the [FAQ](https://github.com/microsoft/vscode-java-test/wiki/FAQ) and our [issue list](https://github.com/microsoft/vscode-java-test/issues) to check if there is an answer to your problem.

## Contributing and feedback

If you are interested in providing feedback or contributing directly to the code base, please read [Contributing to Test Runner for Java](https://github.com/Microsoft/vscode-java-test/blob/main/CONTRIBUTING.md), which covers the following:

- [Questions and Feedback](https://github.com/Microsoft/vscode-java-test/blob/main/CONTRIBUTING.md#questions-and-feedback)
- [Reporting Issues](https://github.com/Microsoft/vscode-java-test/blob/main/CONTRIBUTING.md#reporting-issues)
- [Contributing Fixes](https://github.com/Microsoft/vscode-java-test/blob/main/CONTRIBUTING.md#contributing-fixes)

## Next steps

Read on to find out about:

- [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-debugging.md) - Find out how to debug your Java project with VS Code.
- [Extensions for Java](by-subject/vscode-docs/docs/vscode-docs-docs-java-extensions.md) - Learn about more useful Java extensions for VS Code.
