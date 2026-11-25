---
title: "IntelliSense: Troubleshooting"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/intellisense.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use IntelliSense: Troubleshooting."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense-3.md
---

# IntelliSense

> Source: https://code.visualstudio.com/docs/editing/intellisense.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IntelliSense: Troubleshooting.

## Troubleshooting

If you find IntelliSense has stopped working, the language service may not be running. Try restarting VS Code and this should solve the issue. If you are still missing IntelliSense features after installing a language extension, open an issue in the repository of the language extension.

> [!NOTE]
> In very large workspaces, IntelliSense features may be partially disabled for
> performance reasons. If this happens, try excluding large folders (such as
> node_modules or build output directories) using the setting(files.exclude) or
> setting(search.exclude) settings.

> [!TIP]
> For configuring and troubleshooting JavaScript IntelliSense, see the [JavaScript documentation](by-subject/vscode-docs/docs/vscode-docs-docs-languages-javascript.md).

A particular language extension may not support all the VS Code IntelliSense features. Review the extension's README to find out what is supported. If you think there are issues with a language extension, you can usually find the issue repository for an extension through the [Visual Studio Marketplace](https://marketplace.visualstudio.com/vscode). Navigate to the extension's Details page and select the Support link.

## Next steps

IntelliSense is just one of VS Code's powerful features. Read on to learn more:

* [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) - Learn how to set up debugging for your application.
* [Creating Language extensions](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-programmatic-language-features.md) - Learn how to create extensions that add IntelliSense for new programming languages.
* [GitHub Copilot in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview.md) - Learn how to use AI with GitHub Copilot to enhance your coding.

## Common questions

### Why am I not getting any suggestions?

This can be caused by a variety of reasons. First, try restarting VS Code. If the problem persists, consult the language extension's documentation. For JavaScript-specific troubleshooting, please see the [JavaScript language topic](by-subject/vscode-docs/docs/vscode-docs-docs-languages-javascript.md).

### Why am I not seeing method and variable suggestions?

image of IntelliSense showing no useful suggestions

This issue is caused by missing type declaration (typings) files in JavaScript. Most common JavaScript libraries ship with declaration files or have type declaration files available.

Make sure to install the corresponding npm or yarn package for the library you are using. Learn more about IntelliSense in the [Working with JavaScript](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-working-with-javascript.md) article. For other languages, please consult the extension's documentation.
