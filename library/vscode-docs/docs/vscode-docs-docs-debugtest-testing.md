---
title: "Testing"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/testing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Testing."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-testing-2.md
---

# Testing

> Source: https://code.visualstudio.com/docs/debugtest/testing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Testing.

Visual Studio Code provides tools to discover, run, and debug tests, inspect results, and measure code coverage. This article covers testing extensions, test execution, coverage, and integration with tasks.

AI assistance is optional. If you use GitHub Copilot, you can also add tests with an agent, get help configuring a test framework, and investigate failures.

## About testing in VS Code

Testing support in VS Code is language-specific and depends on the testing extensions you have installed. Language extensions or standalone extensions can implement the testing features for a particular language or testing framework.

VS Code has the following features for testing your code:

* Support multiple testing frameworks: language extensions and standalone testing extensions provide support for various languages and test runners, such as Jest, Mocha, Pytest, JUnit, and more.

* Centralized test management: the Test Explorer provides a centralized place to manage and run the tests in your project. The Test Explorer might automatically discover the tests in your project, depending on the testing extension.

* Integrated test results: view the test status inline in the editor alongside the test code, or view all tests in the Test Explorer. Detailed test results are available in the Test Results panel.

* Debugging: debug your tests to diagnose test failures. Take advantage of the rich [debugging support](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) in VS Code, such as breakpoints, watch variables, and more.

* Test coverage: run tests with coverage to see how much of your code is covered by your tests.

* AI-assisted testing: optionally use GitHub Copilot to add and review tests, inspect your testing setup, and investigate failures.

* Task integration: make your testing work easier by creating tasks to run your tests. You can also run your tests in the background when you change your code.

## Get started with testing in VS Code

To get started with testing in VS Code, follow these steps:

1. Open the Extensions view and install a testing extension for your project. Filter the extensions by the Testing category (_@category:"testing"_).

1. Select the beaker icon (<i class="codicon codicon-beaker"></i>) in the Activity Bar to open the Test Explorer and discover the tests in your project.

1. Run and debug your tests from the Test Explorer or directly from the editor.

## Extensions for testing

You can find extensions that support testing by looking in the [Visual Studio Marketplace](https://marketplace.visualstudio.com/search?target=VSCode&category=Testing&sortBy=Installs). You can also go to the Extensions view (kb(workbench.view.extensions)), and filter by the Testing category.

<div class="marketplace-extensions-testing-tools-curated"></div>

> [!TIP]
> For AI help, ask an agent to [inspect your project's testing setup](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md) and recommend a framework only if one isn't already configured. Review the proposal before installing dependencies. You can also use /setupTests (Experimental) when it is offered in your session's slash-command list.
