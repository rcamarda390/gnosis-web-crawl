---
title: "Java formatting and linting: Set Checkstyle configuration file"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/java/java-linting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Java formatting and linting: Set Checkstyle configuration file."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-linting.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-linting-2.md
---

# Java formatting and linting

> Source: https://code.visualstudio.com/docs/java/java-linting.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Java formatting and linting: Set Checkstyle configuration file.

## Set Checkstyle configuration file

To set the configuration file, right-click the .xml file and select Set the Checkstyle Configuration File.

Set Checkstyle configuration file

You can also trigger the command Checkstyle: Set Checkstyle Configuration File to choose the configuration file in the File Explorer. The extension looks for a checkstyle.xml file in your workspace to make Checkstyle configuration easier. You will also see the two built-in configurations:

* Google's Check
* Sun's Check

The command Checkstyle: Set the Checkstyle Configuration detects potential Checkstyle configuration files and lists them. You can also provide a configuration file by directly writing a URL in the input box.

<video src="images/java-linting/checkstyle-configuration.mp4" autoplay loop muted playsinline controls title="Set checkstyle configuration">
</video>

You can also set the Checkstyle version by using the command Checkstyle: Set the Checkstyle Version.

The command will:

* List the latest Checkstyle version from the main repo.
* List all the downloaded versions.
* List all the supported versions.
* Mark the currently used version with a check symbol.

In addition, you can also bring any 3rd-party modules for Checkstyle by configuring its path. For example, after using the configuration below, you can add <module name="SingleBreakOrContinueCheck"/> or <module name="com.github.sevntu.checkstyle.checks.naming.SingleBreakOrContinueCheck"/> to checkstyle.xml to use those checks.

```json
"java.checkstyle.modules": [ "${workspaceFolder}/src/main/resources/sevntu-checks-1.35.0.jar" ]
```

## Check the style and fix the violations

When editing a Java file, the extension will check the file format and provide Quick Fixes if possible. You can click the lightbulb button in the editor to show the available Quick Fixes.

Fix style violation

For more details about [Checkstyle for Java](https://marketplace.visualstudio.com/items?itemName=shengchen.vscode-checkstyle), visit its [GitHub Repository](https://github.com/jdneo/vscode-checkstyle).
