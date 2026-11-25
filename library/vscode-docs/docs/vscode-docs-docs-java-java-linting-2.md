---
title: "Java formatting and linting: Code analysis on the fly"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/java/java-linting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Java formatting and linting: Code analysis on the fly."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-linting.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-linting-3.md
---

# Java formatting and linting

> Source: https://code.visualstudio.com/docs/java/java-linting.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Java formatting and linting: Code analysis on the fly.

## Code analysis on the fly

Issues are highlighted directly in the editor with hovers to provide detailed explanations.

<video src="images/java-linting/sonarlint.mp4" autoplay loop muted playsinline controls title="Code analysis on the fly">
</video>

Issues found in the opened file can also be reviewed through the Problems panel of VS Code. When applicable, secondary code locations are mentioned so you can understand where the issue originates from (for example, the code path that led to a bug).

## Rule documentation and remediation guidance

For any issues detected, SonarLint provides full documentation about the rule that was violated, and the best coding practice it relates to. This allows you to understand why an issue is raised, and how to fix it.

<video src="images/java-linting/sonarlint-description.mp4" autoplay loop muted playsinline controls title="Rule documentation and remediation guidance">
</video>

## Enabling more quality and security rules

By default, SonarLint provides a wide array of rules to detect bugs and vulnerabilities. More checks can be enabled through the SonarLint Rules view.

<video src="images/java-linting/sonarlint-rules.mp4" autoplay loop muted playsinline controls title="Enabling more quality and security rules">
</video>

For more details about the [SonarLint for VS Code extension](https://marketplace.visualstudio.com/items?itemName=SonarSource.sonarlint-vscode), visit the [SonarLint website](https://www.sonarlint.org/vscode/).

## Checkstyle

With the [Checkstyle for Java](https://marketplace.visualstudio.com/items?itemName=shengchen.vscode-checkstyle) extension, you can use either existing checkstyle configurations (Google's or Sun's Check) or your own customized files for your project. When editing a Java file, the extension will check the file format and provide Quick Fixes if possible on the fly.

Set Checkstyle configuration file using the Checkstyle: Set the Checkstyle Configuration File command and select the Checkstyle file from the dropdown.

<video src="images/java-linting/checkstyle.mp4" autoplay loop muted playsinline controls title="Set checkstyle configuration file command">
</video>

The [Checkstyle for Java](https://marketplace.visualstudio.com/items?itemName=shengchen.vscode-checkstyle) extension supports live linting.

<video src="images/java-linting/checkstyle-live-linting.mp4" autoplay loop muted playsinline controls title="Live linting">
</video>

And batch check.

<video src="images/java-linting/checkstyle-batch.mp4" autoplay loop muted playsinline controls title="Batch check">
</video>

The Problems panel will open when you click the Checkstyle status icon in the Status bar.
