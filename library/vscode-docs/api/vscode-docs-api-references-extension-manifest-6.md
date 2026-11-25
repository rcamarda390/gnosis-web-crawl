---
title: "Extension Manifest: Fields (cont. 10)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/extension-manifest.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Extension Manifest: Fields (cont. 10)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest-5.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest-7.md
---

# Extension Manifest

> Source: https://code.visualstudio.com/api/references/extension-manifest.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Extension Manifest: Fields (cont. 10).

## Fields (cont. 10)

| Name                                                    | Required | Type                                       | Details                                                                                                                                                                                                                                                                                                                |
| ------------------------------------------------------- | :------: | ------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| devDependencies                                       |          | object                                   | Any development Node.js dependencies your extension needs. Exactly the same as [npm's devDependencies](https://docs.npmjs.com/cli/v7/configuring-npm/package-json#devdependencies).                                                                                                                                                   |
| extensionPack                                         |          | array                                    | An array with the ids of extensions that can be installed together. The id of an extension is always ${publisher}.${name}. For example: vscode.csharp.                                                                              |
| extensionDependencies                                 |          | array                                    | An array with the ids of extensions that this extension depends on. The id of an extension is always ${publisher}.${name}. For example: vscode.csharp.                                                                           |

## Fields (cont. 11)

| Name                                                    | Required | Type                                       | Details                                                                                                                                                                                                                                                                                                                |
| ------------------------------------------------------- | :------: | ------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| extensionKind | | array | An array that indicates where the extension should run in remote configurations. Values are ui (run locally), workspace (run on remote machine) or both, with the order setting the preference. For example: [ui, workspace] indicates the extension can run in either location but prefers to run on the local machine. See [here](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-extension-host.md) for more details.                                                                   |
| scripts                                               |          | object                                   | Exactly the same as [npm's scripts](https://docs.npmjs.com/misc/scripts) but with extra VS Code specific fields such as [vscode:prepublish](by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension.md) or [vscode:uninstall](by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest.md).                   |
