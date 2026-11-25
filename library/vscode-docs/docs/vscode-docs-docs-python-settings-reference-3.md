---
title: "Python settings reference: Legacy settings migration"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/settings-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python settings reference: Legacy settings migration."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference-4.md
---

# Python settings reference

> Source: https://code.visualstudio.com/docs/python/settings-reference.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python settings reference: Legacy settings migration.

## Legacy settings migration

If you're migrating from older Python extension settings, the following table shows the mapping to new settings:

| Legacy Setting | New Setting | Notes |
| --- | --- | --- |
| python.venvPath | python-envs.globalSearchPaths or python-envs.workspaceSearchPaths | Legacy setting still works and is merged automatically. Consider migrating to use glob patterns. |
| python.venvFolders | python-envs.globalSearchPaths or python-envs.workspaceSearchPaths | Legacy setting still works and is merged automatically. |
| python.terminal.activateEnvironment | python-envs.terminal.autoActivationType | Set to "off" to disable auto-activation. The new setting takes precedence when configured. |

## Debugger Settings

### General debugging

| Setting (python.debugpy.) | Default | Description | See also |
| --- | --- | --- | --- |
| debugJustMyCode | true | Specifies whether the debugger should only step through user-written code. Disabling allows you to step through library code as well. | [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging.md) |

## Testing settings

### General testing

| Setting (python.testing.) | Default | Description | See also |
| --- | --- | --- | --- |
| autoTestDiscoverOnSaveEnabled | true | Specifies whether to enable or disable auto run test discovery when saving a test file. | [Testing](by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md) |
| cwd | null | Specifies an optional working directory for tests. | [Testing](by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md) |
| debugPort | 3000 | Port number used for debugging of unittest tests. | [Testing](by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md) |
| promptToConfigure | true | Specifies whether VS Code prompts to configure a test framework if potential tests are discovered. | [Testing](by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md)  |

### unittest framework

| Setting (python.testing.) | Default | Description | See also |
| --- | --- | --- | --- |
| unittestArgs | ["-v", "-s", ".", "-p", "*test*.py"] | Arguments to pass to unittest, where each top-level element that's separated by a space is a separate item in the list. | [Testing](by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md) |
| unittestEnabled | false | Specifies whether unittest is enabled for testing. | [Testing](by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md)  |

### pytest framework

| Setting (python.testing.) | Default | Description | See also |
| --- | --- | --- | --- |
| pytestArgs | [] | Arguments to pass to pytest, where each top-level element that's separated by a space is a separate item in the list. When debugging tests with pytest-cov installed, include --no-cov in these arguments. | [Testing](by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md) |
| pytestEnabled | false | Specifies whether pytest is enabled for testing. | [Testing](by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md) |
| pytestPath | "pytest" | Path to pytest. Use a full path if pytest is located outside the current environment. | [Testing](by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md) |

## IntelliSense engine settings

> Note: If you have never changed your language server setting, your language server is set to Pylance via the “Default” setting value.

| Setting (python.) | Default | Description |
| --- | --- | --- |
| languageServer | Default | Defines type of the language server (Default, [Pylance](https://devblogs.microsoft.com/python/announcing-pylance-fast-feature-rich-language-support-for-python-in-visual-studio-code/), Jedi, and None). |

## Python Language Server settings

#### Pylance Language Server

The language server settings apply when python.languageServer is Pylance or Default. If you have difficulties with the language server, see [Troubleshooting](https://github.com/microsoft/pylance-release/blob/main/TROUBLESHOOTING.md) in the language server repository.
