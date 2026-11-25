---
title: "Testing: Task integration"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/testing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Testing: Task integration."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-testing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-testing-4.md
---

# Testing

> Source: https://code.visualstudio.com/docs/debugtest/testing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Testing: Task integration.

## Task integration

Tasks in VS Code can be configured to run scripts and start processes within VS Code, without having to enter a command line or write new code. In VS Code, you can define a default test task that runs your tests, and optionally create keyboard shortcuts to run the tests.

Use the command Tasks: Configure Default Test Task to configure the default test task. VS Code tries to automatically detect the test task, for example based on your package.json file. After you select the default test task, the tasks.json file is opened for you to customize the task.

The following code snippet shows a tasks.json file that specifies the node --test command as the default test task.

```json
{
	"version": "2.0.0",
	"tasks": [
		{
			"type": "npm",
			"script": "test",
			"group": {
				"kind": "test",
				"isDefault": true
			},
			"problemMatcher": [],
			"label": "npm: test",
			"detail": "node --test src/tests/**.js"
		}
	]
}
```

To run the test task, use the command Tasks: Run Test Task or [create a keyboard shortcut](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md) for the command.

Learn more about [using and configuring Tasks](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md).

> [!NOTE]
> Currently, tasks don't have special integration into VS Code's testing functionality, so running tests in a task won't update the user interface. Individual testing extensions can provide specific test automation functionality that integrates in the UI.

## Test configuration settings

There are multiple settings that you can configure to customize the testing experience in VS Code. Each language extension might provide additional settings specific to testing in that language. Here are some common settings that you can configure:

| Setting ID | Details |
|-|-|
| setting(testing.countBadge) | Controls the count badge on the Testing icon on the Activity Bar |
| setting(testing.gutterEnabled) | Configure whether to show the test control in the editor gutter |
| setting(testing.defaultGutterClickAction) | Configure the default action when selecting the gutter test control |
| setting(testing.coverageBarThresholds) | Configure the colors for the coverage bar thresholds for the Test Coverage view |
| setting(testing.displayedCoveragePercent) | Configure what percentage value is displayed in the Test Coverage view (total, statement, or minimum) |
| setting(testing.showCoverageInExplorer) | Configure whether to show the coverage percentage in the Explorer view |

You can find all testing-related settings in the Settings editor (kb(workbench.action.openSettings)).

## Next steps

* Get started with testing in [Python](by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md), [Java](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-testing.md), [C#](by-subject/vscode-docs/docs/vscode-docs-docs-csharp-testing.md), or [Ruby](by-subject/vscode-docs/docs/vscode-docs-docs-languages-ruby.md)

* Follow the workflow to [add and validate tests with an agent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md)

* Learn more about [using and configuring Tasks](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md)
