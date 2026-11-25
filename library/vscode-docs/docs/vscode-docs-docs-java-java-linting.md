---
title: "Java formatting and linting"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/java/java-linting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Java formatting and linting."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-linting-2.md
---

# Java formatting and linting

> Source: https://code.visualstudio.com/docs/java/java-linting.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Java formatting and linting.

[Language Support for Java™ by Red Hat](https://marketplace.visualstudio.com/items?itemName=redhat.java) also provides [formatting settings](https://github.com/redhat-developer/vscode-java/wiki/Formatter-settings). You can export an Eclipse formatter file and then use it for your project in VS Code.

In addition, there are also the [Checkstyle for Java](https://marketplace.visualstudio.com/items?itemName=shengchen.vscode-checkstyle) and [SonarLint](https://marketplace.visualstudio.com/items?itemName=SonarSource.sonarlint-vscode) extensions, which provide features for live linting and code analysis.

## Formatter

You can use Format Document command to format a Java file. If you didn't specify a formatter profile before, the Java file will be formatted using default settings.

<video src="images/java-linting/formatting.mp4" autoplay loop muted playsinline controls title="Format document">
</video>

## Applying formatter settings

You can apply formatter settings from an existing formatter profile in Eclipse scheme. For example, to apply an [archived Google Style formatter profile](https://raw.githubusercontent.com/google/styleguide/eaa0a05ec282e893ba314f1e6aeb9ef9f6674249/eclipse-java-google-style.xml) to your Java project, set the following property in settings.json:

```json
"java.format.settings.url": "https://raw.githubusercontent.com/google/styleguide/eaa0a05ec282e893ba314f1e6aeb9ef9f6674249/eclipse-java-google-style.xml",
```

The property can be set to a URL or a local file path. If the formatter XML file contains more than one profile, you can specify the profile name:

```json
"java.format.settings.profile": "GoogleStyle",
```

After setting the formatter profile, the Format Document command will use the specific profile to format your Java files.

## Editing formatter settings

The [Extension Pack for Java](https://marketplace.visualstudio.com/items?itemName=vscjava.vscode-java-pack) provides an editor to help users edit an existing formatter profile. You can open the editor with the command Java: Open Java Formatter Settings with Preview. In the editor, you can change the formatter settings and preview the effects. After saving the current editor, the changes will be saved to the formatter profile.

<video src="images/java-linting/formatting-editing.mp4" autoplay loop muted playsinline controls title="Editing formatter settings">
</video>

> Note: the formatter settings editor supports only local formatter profile. If your workspace contains a remote formatter profile, it will guide you to download it in .vscode folder.

When editing settings in the editor, you can preview the changes' effects in the right Preview panel.

<video src="images/java-linting/formatting-preview.mp4" autoplay loop muted playsinline controls title="Preview formatting effects">
</video>

You can also undo and redo changes.

<video src="images/java-linting/formatting-undoredo.mp4" autoplay loop muted playsinline controls title="Undo and redo changes to formatting effects">
</video>

## SonarLint

[SonarLint](https://marketplace.visualstudio.com/items?itemName=SonarSource.sonarlint-vscode) is an easy-to-use extension that helps you find and fix bugs and security issues as you code. The extension runs in the background and, just like a spell checker, highlights source code issues that pose a quality or security concern. The extension not only tells you what the issue is but also provides in-context guidance on why it's harmful and how to fix it, with examples. The extension supports over [500+ Java rules](https://rules.sonarsource.com/java) and includes several [Quick Fixes](https://rules.sonarsource.com/java/quickfix) to automatically fix certain quality issues.
