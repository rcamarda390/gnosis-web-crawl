---
title: "Extension Manifest"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/extension-manifest.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Extension Manifest."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest-2.md
---

# Extension Manifest

> Source: https://code.visualstudio.com/api/references/extension-manifest.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Extension Manifest.

Every Visual Studio Code extension needs a manifest file package.json at the root of the extension directory structure.

## Fields

| Name                                                    | Required | Type                                       | Details                                                                                                                                                                                                                                                                                                                |
| ------------------------------------------------------- | :------: | ------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| name                                                  |    Y     | string                                   | The name of the extension - should be all lowercase with no spaces.<br>The name must be unique to the Marketplace.                                                                                                                                                                                                                                                    |
| version                                               |    Y     | string                                   | [SemVer](https://semver.org/) compatible version.                                                                                                                                                                                                                                                                      |

## Fields (cont. 1)

| Name                                                    | Required | Type                                       | Details                                                                                                                                                                                                                                                                                                                |
| ------------------------------------------------------- | :------: | ------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| publisher                                             |    Y     | string                                   | The [publisher identifier](by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension.md)                                                                                                                                                                                                          |
| engines                                               |    Y     | object                                   | An object containing at least the vscode key matching the versions of VS Code that the extension is [compatible](by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension.md) with. Cannot be *. For example: ^0.10.5 indicates compatibility with a minimum VS Code version of 0.10.5. |
