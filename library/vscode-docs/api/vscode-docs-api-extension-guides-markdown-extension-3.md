---
title: "Markdown Extension: Connect the iframe editor"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/markdown-extension.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Markdown Extension: Connect the iframe editor."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-markdown-extension.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-markdown-extension-2.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-markdown-extension-4.md
---

# Markdown Extension

> Source: https://code.visualstudio.com/api/extension-guides/markdown-extension.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Markdown Extension: Connect the iframe editor.

## Connect the iframe editor

Install and bundle the experimental @vscode/web-editors package into the iframe application. The package synchronizes content, read-only state, and sizing between the code block and the iframe.

The HTML entry point can load a bundled JavaScript module:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Task progress editor</title>
</head>
<body>
  <textarea id="editor"></textarea>
  <script type="module" src="./dist/main.js"></script>
</body>
</html>
```

Connect the iframe to its parent window, apply user edits to the root content value, and respond to updates from the host:

```ts
import { WebEditorClient } from '@vscode/web-editors';

const editor = document.querySelector<HTMLTextAreaElement>('#editor');
if (!editor) {
  throw new Error('Task progress editor element not found');
}

const client = await WebEditorClient.connect({
  connection: 'windowParent',
  contentType: 'text'
});

const updateContent = (content: unknown) => {
  if (typeof content === 'string' && editor.value !== content) {
    editor.value = content;
  }
};

updateContent(client.getContent());
editor.readOnly = client.getReadOnly();

client.onDidChangeContent(event => updateContent(event.content));
client.onDidChangeReadOnly(event => {
  editor.readOnly = event.readOnly;
});

editor.addEventListener('input', () => {
  client.applyEdits([{
    kind: 'replace',
    path: [],
    newValue: editor.value
  }]);
});

const resizeObserver = new ResizeObserver(() => {
  client.reportSize(document.documentElement.scrollHeight);
});
resizeObserver.observe(document.documentElement);

window.addEventListener('beforeunload', () => {
  resizeObserver.disconnect();
  client.dispose();
}, { once: true });
```

## Resolve editors from the extension host

Use an exportApi source when the extension host needs to choose the HTML dynamically or communicate with an iframe runtime. Register the source with API version 2:

```json
{
  "contributes": {
    "markdown.codeBlockEditorProviders": [
      {
        "id": "taskProgress",
        "selector": {
          "languagePrefix": "task-progress"
        },
        "source": {
          "kind": "exportApi",
          "apiVersion": 2
        },
        "runtimeKey": "task-progress-v1",
        "contentType": "text",
        "initialHeight": 80
      }
    ]
  }
}
```

Return the markdownCodeBlockEditors.apiV2 API from the extension's activate function. The provider ID returned by getProvider must match the contribution's id.
