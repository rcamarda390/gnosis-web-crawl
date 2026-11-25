---
title: "Developing in WSL: As an extension author, what do I need to do?"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/wsl.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Developing in WSL: As an extension author, what do I need to do?."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl-5.md
---

# Developing in WSL

> Source: https://code.visualstudio.com/docs/remote/wsl.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Developing in WSL: As an extension author, what do I need to do?.

## As an extension author, what do I need to do?

The VS Code extension API abstracts away local/remote details so most extensions will work without modification. However, given extensions can use any node module or runtime they want, there are situations where adjustments may need to be made. We recommend you test your extension to be sure that no updates are required. See [Supporting Remote Development](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md) for details.

## Questions or feedback

- See [Tips and Tricks](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) or the [FAQ](by-subject/vscode-docs/docs/vscode-docs-docs-remote-faq.md).
- Search on [Stack Overflow](https://stackoverflow.com/questions/tagged/vscode-remote).
- Add a [feature requests](https://aka.ms/vscode-remote/feature-requests) or [report a problem](https://aka.ms/vscode-remote/issues/new).
- Contribute to [our documentation](https://github.com/microsoft/vscode-docs) or [VS Code itself](https://github.com/microsoft/vscode).
- See our [CONTRIBUTING](https://aka.ms/vscode-remote/contributing) guide for details.
