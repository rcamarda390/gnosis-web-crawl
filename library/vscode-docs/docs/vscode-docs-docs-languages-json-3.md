---
title: "Editing JSON with Visual Studio Code: Use rich formatting in hovers"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/json.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Editing JSON with Visual Studio Code: Use rich formatting in hovers."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-json.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-json-2.md
---

# Editing JSON with Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/json.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Editing JSON with Visual Studio Code: Use rich formatting in hovers.

## Use rich formatting in hovers

VS Code will use the standard description field from the [JSON Schema specification](https://json-schema.org/specification) in order to provide information about properties on hover and during autocomplete.

If you want your descriptions to support formatting like links, you can opt in by using [Markdown](by-subject/vscode-docs/docs/vscode-docs-docs-languages-markdown.md) in your formatting with the markdownDescription property.

```json
{
   "$schema": "http://json-schema.org/draft-07/schema#",
   "type": "object",
   "properties": {
       "name" : {
           "type": "string",
           "description": "The name of the entry",
           "markdownDescription": "The name of the entry. [See the documentation](https://example.com)"
       }
   }
}
```

Note that markdownDescription is not part of the JSON schema specification but a VS Code-specific schema extension.

## Offline mode

setting(json.schemaDownload.enable) controls whether the JSON extension fetches JSON schemas from http and https.

A warning triangle will show in the status bar when the current editor would like to use schemas that cannot be downloaded.
