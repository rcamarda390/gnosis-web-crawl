---
title: "Contribution Points"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/contribution-points.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Contribution Points."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-2.md
---

# Contribution Points

> Source: https://code.visualstudio.com/api/references/contribution-points.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Contribution Points.

Contribution Points are a set of JSON declarations that you make in the contributes field of the package.json [Extension Manifest](by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest.md). Your extension registers Contribution Points to extend various functionalities within Visual Studio Code. Here is a list of all available Contribution Points:

## Contribution Points (continued 1)

- [authentication](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [breakpoints](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [chatAgents](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [chatInstructions](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [chatPromptFiles](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [chatSkills](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [colors](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [commands](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [configuration](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [configurationDefaults](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [customEditors](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [debuggers](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [grammars](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [icons](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [iconThemes](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [jsonValidation](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [keybindings](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [languages](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [languageModelChatProviders](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [languageModelTools](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [localizations](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [menus](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [notebookRenderer](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [notebooks](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [problemMatchers](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)

## Contribution Points (continued 2)

- [problemPatterns](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [productIconThemes](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [resourceLabelFormatters](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [semanticTokenModifiers](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [semanticTokenScopes](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [semanticTokenTypes](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [snippets](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [submenus](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [taskDefinitions](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [terminal](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [themes](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [typescriptServerPlugins](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [views](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [viewsContainers](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [viewsWelcome](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [walkthroughs](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)

## contributes.authentication

Contributes an authentication provider. This will set up an activation event for your provider and display it in your extension's features.

```json
{
  "contributes": {
    "authentication": [
      {
        "label": "Azure DevOps",
        "id": "azuredevops"
      }
    ]
  }
}
```
