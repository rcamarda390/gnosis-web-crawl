---
title: "Extension Manifest: Fields (cont. 8)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/extension-manifest.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Extension Manifest: Fields (cont. 8)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest-4.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest-6.md
---

# Extension Manifest

> Source: https://code.visualstudio.com/api/references/extension-manifest.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Extension Manifest: Fields (cont. 8).

## Fields (cont. 8)

| Name                                                    | Required | Type                                       | Details                                                                                                                                                                                                                                                                                                                |
| ------------------------------------------------------- | :------: | ------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| markdown                                              |          | string                                   | Controls the Markdown rendering engine used in the Marketplace. Either github (default) or standard.                                                                                                                                                                                                               |
| qna                                                   |          | marketplace (default), string, false | Controls the Q & A link in the Marketplace. Set to marketplace to enable the default Marketplace Q & A site. Set to a string to provide the URL of a custom Q & A site. Set to false to disable Q & A altogether.                                                                                              |

## Fields (cont. 9)

| Name                                                    | Required | Type                                       | Details                                                                                                                                                                                                                                                                                                                |
| ------------------------------------------------------- | :------: | ------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| sponsor |                                             | object | Specify the location from where users can sponsor your extension. This is an object with a single property url, which links to a page where users can sponsor your extension.                                                                                                                                                                                     |
| dependencies                                          |          | object                                   | Any runtime Node.js dependencies your extensions needs. Exactly the same as [npm's dependencies](https://docs.npmjs.com/cli/v7/configuring-npm/package-json#dependencies).                                                                                                                                                            |
