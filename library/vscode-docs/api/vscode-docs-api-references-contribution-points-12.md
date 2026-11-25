---
title: "Contribution Points: contributes.languages"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/contribution-points.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Contribution Points: contributes.languages."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-11.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-13.md
---

# Contribution Points

> Source: https://code.visualstudio.com/api/references/contribution-points.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Contribution Points: contributes.languages.

## contributes.languages

Contribute definition of a programming language. This will introduce a new language or enrich the knowledge VS Code has about a language.

The main effects of contributes.languages are:

- Define a languageId that can be reused in other parts of VS Code API, such as vscode.TextDocument.languageId and the onLanguage Activation Events.
  - You can contribute a human-readable label using the aliases field. The first item in the list will be used as the human-readable label.
- Associate file name extensions (extensions), file names (filenames), file name [glob patterns](https://code.visualstudio.com/docs/editor/glob-patterns) (filenamePatterns), files that begin with a specific line (such as hashbang) (firstLine), and mimetypes to that languageId.
- Contribute a set of [Declarative Language Features](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-overview.md) for the contributed language. Learn more about the configurable editing features in the [Language Configuration Guide](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-language-configuration-guide.md).
- Contribute an icon which can be used in file icon themes if the active theme does not contain an icon for the language. Learn more in [Language default icons](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-file-icon-theme.md).

### language example

```json
{
  "contributes": {
    "languages": [
      {
        "id": "python",
        "extensions": [".py"],
        "aliases": ["Python", "py"],
        "filenames": [],
        "firstLine": "^#!/.*\\bpython[0-9.-]*\\b",
        "configuration": "./language-configuration.json",
        "icon": {
          "light": "./icons/python-light.png",
          "dark": "./icons/python-dark.png"
        }
      }
    ]
  }
}
```

## contributes.languageModelChatProviders

Contributes a language model chat provider to VS Code, enabling extensions to supply custom language models that users can select in the model picker. Each provider manages its own set of models and handles chat requests on their behalf.

Register one entry per provider, giving it a unique vendor ID. Then use vscode.lm.registerLanguageModelChatProvider in your extension activation to wire up the implementation.

```json
{
  "contributes": {
    "languageModelChatProviders": [
      {
        "vendor": "my-provider",
        "displayName": "My Provider"
      }
    ]
  }
}
```

To let users configure the provider (for example, to enter API keys), add a configuration schema. Mark sensitive fields with "secret": true so they are stored securely:

### languageModelChatProviders properties

| Property | Type | Required | Description |
| -------- | ---- | -------- | ----------- |
| vendor | string | Yes | Unique identifier for the provider, used as the first argument to vscode.lm.registerLanguageModelChatProvider. |
| displayName | string | Yes | Human-readable name shown in the model picker UI. |
| configuration | object | No | A JSON schema describing configuration options for the provider (for example, API keys). Properties can be marked "secret": true to store them securely. This is the recommended way to let users configure a provider. |
| managementCommand | string | No | _Deprecated. Use configuration instead._ Command ID that opens a UI for managing this provider. Must be declared in contributes.commands. |
| when | string | No | A [when clause](by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md) that controls whether this provider appears in the Manage Models list. |

See the [Language Model Chat Provider API guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-language-model-chat-provider.md) for full implementation details.
