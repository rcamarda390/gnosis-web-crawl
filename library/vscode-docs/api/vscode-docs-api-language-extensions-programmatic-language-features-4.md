---
title: "Programmatic Language Features: Language Features Listing (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/language-extensions/programmatic-language-features.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Programmatic Language Features: Language Features Listing (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-programmatic-language-features.md
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-programmatic-language-features-3.md
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-programmatic-language-features-5.md
---

# Programmatic Language Features

> Source: https://code.visualstudio.com/api/language-extensions/programmatic-language-features.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Programmatic Language Features: Language Features Listing (cont. 5).

## Language Features Listing (cont. 5)

| VS Code API                                                                                                                       | LSP method                                                                                                                                                                                                                               |
| --------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [registerDocumentLinkProvider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md)                               | [DocumentLink](https://microsoft.github.io/language-server-protocol/specification#textDocument_documentLink) & [DocumentLink Resolve](https://microsoft.github.io/language-server-protocol/specification#documentLink_resolve)                   |
| [registerColorProvider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md)                                     | [DocumentColor](https://microsoft.github.io/language-server-protocol/specification#textDocument_documentColor) & [Color Presentation](https://microsoft.github.io/language-server-protocol/specification#textDocument_colorPresentation) |
| [registerDocumentFormattingEditProvider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md)           | [Formatting](https://microsoft.github.io/language-server-protocol/specification#textDocument_formatting)                                                                                                                                 |

## Language Features Listing (cont. 6)

| VS Code API                                                                                                                       | LSP method                                                                                                                                                                                                                               |
| --------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [registerDocumentRangeFormattingEditProvider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) | [RangeFormatting](https://microsoft.github.io/language-server-protocol/specification#textDocument_rangeFormatting)                                                                                                                       |
| [registerOnTypeFormattingEditProvider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md)               | [OnTypeFormatting](https://microsoft.github.io/language-server-protocol/specification#textDocument_onTypeFormatting)                                                                                                                     |
| [registerRenameProvider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md)                                           | [Rename](https://microsoft.github.io/language-server-protocol/specification#textDocument_rename) & [Prepare Rename](https://microsoft.github.io/language-server-protocol/specification#textDocument_prepareRename)                       |
