---
title: "Language Server Extension Guide: Explaining the 'Language Server'"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/language-extensions/language-server-extension-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Language Server Extension Guide: Explaining the 'Language Server'."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-language-server-extension-guide.md
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-language-server-extension-guide-3.md
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-language-server-extension-guide-5.md
---

# Language Server Extension Guide

> Source: https://code.visualstudio.com/api/language-extensions/language-server-extension-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Language Server Extension Guide: Explaining the 'Language Server'.

## Explaining the 'Language Server'

> Note: The 'Server' implementation cloned from the GitHub repository has the final walkthrough implementation. To follow the walkthrough, you can create a new server.ts or modify the contents of the cloned version.

In the example, the server is also implemented in TypeScript and executed using Node.js. Since VS Code already ships with a Node.js runtime, there is no need to provide your own, unless you have specific requirements for the runtime.

The source code for the Language Server is at /server. The interesting section in the server's package.json file is:

```json
"dependencies": {
    "vscode-languageserver": "^9.0.1",
    "vscode-languageserver-textdocument": "^1.0.11"
}
```

This pulls in the vscode-languageserver libraries.

Below is a server implementation that uses the provided text document manager that synchronizes text documents by always sending incremental deltas from VS Code to the server.
