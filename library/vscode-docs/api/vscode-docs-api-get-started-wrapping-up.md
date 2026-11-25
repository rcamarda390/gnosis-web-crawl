---
title: "Wrapping Up"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/get-started/wrapping-up.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Wrapping Up."
relates_to:
---

# Wrapping Up

> Source: https://code.visualstudio.com/api/get-started/wrapping-up.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Wrapping Up.

In the [Your First Extension](by-subject/vscode-docs/api/vscode-docs-api-get-started-your-first-extension.md) topic, you learned how to create, run, and debug an extension. In the [Extension Anatomy](by-subject/vscode-docs/api/vscode-docs-api-get-started-extension-anatomy.md) topic, you learned fundamental concepts to Visual Studio Code extension development. However, we have only seen the tip of the iceberg, and here are some suggested routes for furthering your VS Code extension development skills.

## Extension Capabilities

In this section, we split the [VS Code API](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) and [Contribution Points](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) into a few categories, each with short descriptions as to what your extension could achieve. Validate that your extension idea is achievable by reviewing the [VS Code API](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) or reading the [Extension Capabilities](by-subject/vscode-docs/api/vscode-docs-api-extension-capabilities-overview.md) section for new extension ideas.

## Guides & Samples

We have a great collection of sample extensions that you can adapt from, and some of them include a detailed guide that explains the source code. You can find all samples and guides in the [Extension Guide Listing](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-overview.md) or the [vscode-extension-samples](https://github.com/microsoft/vscode-extension-samples) repository.

## UX Guidelines

To help make your extension fit seamlessly into the VS Code user interface, refer to the [UX Guidelines](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-overview.md), where you'll learn the best practices for creating extension UI and conventions for following the preferred VS Code workflows.

## Issue Reporting

VS Code users can report issues by using the Help: Report Issue... command (workbench.action.openIssueReporter), or by typing issue   in Quick Open (workbench.action.quickOpen) and then selecting an installed extension. This provides a consistent experience for users to report issues for the core product or installed extensions.

As an extension author, you can integrate your extension in the Help: Report Issue... issue reporter flow, instead of contributing a separate issue reporter command. This integration also enables you to attach any additional information when users report an issue.

To integrate in the issue reporter flow, you need to contribute a custom command and an issue/reporter menu contribution point. This custom command will invoke openIssueReporter.

An example of a contributed command and menu for contributes in package.json (See [Contribution Points](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) for adding a menu contribution and command):

``` json
"commands": [
    {
        "command": "extension.myCommand",
        "title": "Report Issue"
    }
],
    "menus": {
        "issue/reporter": [
            {
                "command": "extension.myCommand"
            }
        ]
    }

```

We ask extensions that previously contributed a workbench.action.openIssueReporter command in the command palette to start using this new issue reporting flow.

## Testing and Publishing

This section includes topics that help you develop high-quality VS Code extensions. For example, you can learn

- How to add [integration tests](by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-testing-extension.md) for your extension
- How to [publish your extension](by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension.md) to the VS Code [Marketplace](https://marketplace.visualstudio.com/)
- How to set up [Continuous Integration](by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-continuous-integration.md) for your extension
