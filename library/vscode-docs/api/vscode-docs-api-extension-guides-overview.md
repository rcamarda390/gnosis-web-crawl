---
title: "Extension Guides"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Extension Guides."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-overview-2.md
---

# Extension Guides

> Source: https://code.visualstudio.com/api/extension-guides/overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Extension Guides.

Once you have learned the basics of Visual Studio Code Extension API in the [Hello World](by-subject/vscode-docs/api/vscode-docs-api-get-started-your-first-extension.md) sample, it's time to build some real-world extensions. While the [Extension Capabilities](by-subject/vscode-docs/api/vscode-docs-api-extension-capabilities-overview.md) section offers high-level overviews of what an extension can do, this section contains a list of detailed code guides and samples that explains how to use a specific VS Code API.

In each guide or sample, you can expect to find:

- Thoroughly commented source code.
- A gif or image showing the usage of the sample extension.
- Instructions for running the sample extension.
- Listing of VS Code API being used.
- Listing of Contribution Points being used.
- Real-world extensions resembling the sample.
- Explanation of API concepts.

## Guides & Samples

Here are the guides on the VS Code website, including their usage of the [VS Code API](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) and [Contribution Points](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md). Don't forget to refer to the [UX Guidelines](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-overview.md) to learn the user interface best practices for creating extensions.

| Guide on VS Code Website | API & Contribution |
| --- | --- |
| [Command](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-command.md) | [commands](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md)<br>[contributes.commands](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) |
| [Color Theme](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-color-theme.md) | [contributes.themes](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) |
| [File Icon Theme](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-file-icon-theme.md) | [contributes.iconThemes](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) |
| [Product Icon Theme](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-product-icon-theme.md) | [contributes.productIconThemes](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) |
| [Tree View](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-tree-view.md) | [window.createTreeView](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md)<br>[window.registerTreeDataProvider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md)<br>[TreeView](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md)<br>[TreeDataProvider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md)<br>[contributes.views](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)<br>[contributes.viewsContainers](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) |
