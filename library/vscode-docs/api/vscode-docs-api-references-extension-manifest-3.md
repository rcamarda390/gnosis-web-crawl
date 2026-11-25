---
title: "Extension Manifest: Fields (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/extension-manifest.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Extension Manifest: Fields (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest-2.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest-4.md
---

# Extension Manifest

> Source: https://code.visualstudio.com/api/references/extension-manifest.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Extension Manifest: Fields (cont. 4).

## Fields (cont. 4)

| Name                                                    | Required | Type                                       | Details                                                                                                                                                                                                                                                                                                                |
| ------------------------------------------------------- | :------: | ------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| keywords                                              |          | array                                    | An array of keywords to make it easier to find the extension. These are included with other extension Tags on the Marketplace. This list is currently limited to 30 keywords.                                                                                                                                   |
| galleryBanner                                         |          | object                                   | Helps format the Marketplace header to match your icon. See details below.                                                                                                                                                                                                                                             |

## Fields (cont. 5)

| Name                                                    | Required | Type                                       | Details                                                                                                                                                                                                                                                                                                                |
| ------------------------------------------------------- | :------: | ------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| preview                                               |          | boolean                                  | Sets the extension to be flagged as a Preview in the Marketplace.                                                                                                                                                                                                                                                      |
| main                                                  |          | string                                   | The entry point to your extension.                                                                                                                                                                                                                                                                                     |
