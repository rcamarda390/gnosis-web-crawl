---
title: "Using C++ Development Tools with GitHub Copilot Chat: Run CTest (RunCTest_CMakeTools)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/cpp-devtools.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Using C++ Development Tools with GitHub Copilot Chat: Run CTest (RunCTest_CMakeTools)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-cpp-devtools.md
---

# Using C++ Development Tools with GitHub Copilot Chat

> Source: https://code.visualstudio.com/docs/cpp/cpp-devtools.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Using C++ Development Tools with GitHub Copilot Chat: Run CTest (RunCTest_CMakeTools).

## Run CTest (RunCTest_CMakeTools)

What it does: Runs test suite defined by CTest in your project

Example Use Case:
*Fix code according to unit tests*

Screenshot of the Chat view, showing a prompt to fix failing unit tests, which invokes run ctest.

## Tips for Effective Prompts

- Be specific: Identify the exact symbol, file, or component you're asking about (for example, "refactor the getConfig() function" rather than "make this faster")
- Reference context: Ask Copilot Chat to consider specific files, functions, or modules when analyzing changes
- Directly reference tools: Directly reference relevant tools using # in chat to ensure invocation.
- Use custom instructions: Set up [custom instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md) to guide Copilot Chat. See example custom instructions for improving call rates of C++ tools documented [in the awesome-copilot repo](https://github.com/github/awesome-copilot/blob/main/instructions/cpp-language-service-tools.instructions.md?plain=1).
- Leverage latest models: Use the latest AI models that support tool-calling for the most accurate code understanding and tool usage
- Optimize tool performance: Only enable relevant tools to your development workflow to avoid context bloat

## When to Use Each Tool

Symbol Information: Use when you need to understand the structure of existing code or verify properties before making changes.

Symbol References: Use when refactoring to identify all usages and ensure changes don't break existing code.

Call Hierarchy: Use when analyzing dependencies, understanding call chains, or planning module migrations.

CMake Build: Use when troubleshooting build issues or verifying that changes compile successfully.

CTest: Use when validating changes against your test suite or debugging test failures.
