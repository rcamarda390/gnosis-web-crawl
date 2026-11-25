---
title: "Language Server Extension Guide: Common questions"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/language-extensions/language-server-extension-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Language Server Extension Guide: Common questions."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-language-server-extension-guide.md
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-language-server-extension-guide-12.md
---

# Language Server Extension Guide

> Source: https://code.visualstudio.com/api/language-extensions/language-server-extension-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Language Server Extension Guide: Common questions.

## Common questions

### When I try to attach to the server, I get "cannot connect to runtime process (timeout after 5000 ms)"?

You will see this timeout error if the server isn't running when you try to attach the debugger. The client starts the language server so make sure you have started the client in order to have a running server. You may also need to disable your client breakpoints if they are interfering with starting the server.

### I have read through this guide and the [LSP Specification](https://microsoft.github.io/language-server-protocol/), but I still have unresolved questions. Where can I get help?

Please open an issue at [https://github.com/microsoft/language-server-protocol](https://github.com/microsoft/language-server-protocol).
