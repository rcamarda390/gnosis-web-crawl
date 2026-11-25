---
title: "Extension Manifest: Fields (cont. 12)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/extension-manifest.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Extension Manifest: Fields (cont. 12)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest-6.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest-8.md
---

# Extension Manifest

> Source: https://code.visualstudio.com/api/references/extension-manifest.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Extension Manifest: Fields (cont. 12).

## Fields (cont. 12)

| Name                                                    | Required | Type                                       | Details                                                                                                                                                                                                                                                                                                                |
| ------------------------------------------------------- | :------: | ------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| icon                                                  |          | string                                   | The path to the icon of at least 128x128 pixels (256x256 for Retina screens).                                                                                                                                                                                                                                          |
| pricing                                               |         | string                                   | The pricing information for the extension. Allowed values: Free, Trial. Default: Free. See [here](by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension.md) for more details. |
| capabilities                                               |         | object                                   | An object describing the extension's capabilities in limited workspaces: [untrustedWorkspaces](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-workspace-trust.md), [virtualWorkspaces](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-virtual-workspaces.md). |

## Fields (cont. 13)

Also check [npm's package.json reference](https://docs.npmjs.com/cli/v7/configuring-npm/package-json).

## Example

Here is a complete package.json

```json
{
  "name": "wordcount",
  "displayName": "Word Count",
  "version": "0.1.0",
  "publisher": "ms-vscode",
  "description": "Markdown Word Count Example - reports out the number of words in a Markdown file.",
  "author": {
    "name": "sean"
  },
  "categories": ["Other"],
  "icon": "images/icon.png",
  "galleryBanner": {
    "color": "#C80000",
    "theme": "dark"
  },
  "pricing": "Free",
  "activationEvents": ["onLanguage:markdown"],
  "engines": {
    "vscode": "^1.0.0"
  },
  "main": "./out/extension",
  "scripts": {
    "vscode:prepublish": "node ./node_modules/vscode/bin/compile",
    "compile": "node ./node_modules/vscode/bin/compile -watch -p ./"
  },
  "devDependencies": {
    "@types/vscode": "^0.10.x",
    "typescript": "^1.6.2"
  },
  "license": "SEE LICENSE IN LICENSE.txt",
  "bugs": {
    "url": "https://github.com/microsoft/vscode-wordcount/issues",
    "email": "sean@contoso.com"
  },
  "repository": {
    "type": "git",
    "url": "https://github.com/microsoft/vscode-wordcount.git"
  },
  "homepage": "https://github.com/microsoft/vscode-wordcount/blob/main/README.md"
}
```
