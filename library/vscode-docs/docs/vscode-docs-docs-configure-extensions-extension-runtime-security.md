---
title: "Extension runtime security"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/extensions/extension-runtime-security.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Extension runtime security."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-runtime-security-2.md
---

# Extension runtime security

> Source: https://code.visualstudio.com/docs/configure/extensions/extension-runtime-security.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Extension runtime security.

[Extensions](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md) greatly enhance the functionality of Visual Studio Code. They can also introduce risks, such as malicious code execution and data privacy concerns. The [Visual Studio Marketplace](https://marketplace.visualstudio.com/vscode) has many ways to protect you from bad extensions. In addition, VS Code gives you several indicators of an extension's reliability.

This document outlines the runtime permissions of extensions in VS Code and the measures in place to protect you from malicious extensions. You'll learn how to make an informed decision about the reliability of an extension before installing it.

## About extension runtime permissions

The [extension host](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-extension-host.md) is responsible for running extensions in VS Code. The extension host has the same permissions as VS Code itself. This means that any action that VS Code can perform, an extension can also perform through the extension host.

For example, an extension can read and write files on your machine, make network requests, run external processes, and modify workspace settings.

## Extension publisher trust

As of VS Code release 1.97, when you first install an extension from a third-party publisher, VS Code shows a dialog prompting you to confirm that you trust the publisher of that extension.

When you trust the publisher of an extension pack or an extension with dependencies on other extensions, you are also trusting the publishers of the dependent extensions.

Publishers for extensions that you installed previously are considered trusted and are automatically added to the list of trusted publishers.

You can manage the list of trusted extensions by using the Extensions: Manage Trusted Extensions Publishers command.

> [!IMPORTANT]
> When you install extensions by using the [VS Code command line](by-subject/vscode-docs/docs/vscode-docs-docs-configure-command-line.md), the extension's publisher is not automatically trusted.

## Determine extension reliability

Before you install an extension, you can take various steps to determine if it's reliable. The Visual Studio Marketplace provides you with information about the extension to help you make an informed decision:

* Ratings & Reviews: Read what others think about the extension.

* Q & A: Review existing questions and the level of the publisher's responsiveness. You can also engage with the extension's publisher if you have concerns.

* Issues, Repository, and License: Check if the publisher provided these and if they have the support you expect.

* Verified Publisher: Use the blue check mark next to the publisher's name and domain name as an extra signal of trust. The check mark indicates that the publisher has proven domain-name ownership to the Marketplace. It also shows that the Marketplace has verified both the existence of the domain name and the good standing of the publisher on the Marketplace for at least six months.

Verified publisher

> [!TIP]
> If you want to enforce which extensions are allowed to be used in your organization, check out how to [configure allowed extensions in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-extensions.md).
