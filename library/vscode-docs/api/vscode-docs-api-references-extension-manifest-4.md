---
title: "Extension Manifest: Fields (cont. 6)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/extension-manifest.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Extension Manifest: Fields (cont. 6)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest-3.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest-5.md
---

# Extension Manifest

> Source: https://code.visualstudio.com/api/references/extension-manifest.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Extension Manifest: Fields (cont. 6).

## Fields (cont. 6)

| Name                                                    | Required | Type                                       | Details                                                                                                                                                                                                                                                                                                                |
| ------------------------------------------------------- | :------: | ------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| browser                                               |          | string                                   | The entry point to your [Web extension](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-web-extensions.md).                                                                                                                                                                                                                                                                                     |
| [contributes](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)    |          | object                                   | An object describing the extension's [contributions](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md).                                                                                                                                                                                                                             |

## Fields (cont. 7)

| Name                                                    | Required | Type                                       | Details                                                                                                                                                                                                                                                                                                                |
| ------------------------------------------------------- | :------: | ------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [activationEvents](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md) |          | array                                    | An array of the [activation events](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md) for this extension.                                                                                                                                                                                                                             |
| badges                                                |          | array                                    | Array of [approved](by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest.md) badges to display in the sidebar of the Marketplace's extension page. Each badge is an object containing 3 properties: url for the badge's image URL, href for the link users will follow when clicking the badge and description.       |
