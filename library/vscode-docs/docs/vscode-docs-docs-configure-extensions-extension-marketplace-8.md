---
title: "Extension Marketplace: My extensions don't synchronize when connected to a remote window"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/extensions/extension-marketplace.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Extension Marketplace: My extensions don't synchronize when connected to a remote window."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace-7.md
---

# Extension Marketplace

> Source: https://code.visualstudio.com/docs/configure/extensions/extension-marketplace.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Extension Marketplace: My extensions don't synchronize when connected to a remote window.

## My extensions don't synchronize when connected to a remote window

[Settings Sync](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-sync.md) lets you share your Visual Studio Code configurations such as settings, keyboard shortcuts, and installed extensions across your machines so you are always working with your favorite setup.

VS Code does not synchronize your extensions to or from a [remote](by-subject/vscode-docs/docs/vscode-docs-docs-remote-remote-overview.md) window, such as when you're connected to SSH, a development container (devcontainer), or WSL.

## Can I allow or block specific extensions in my organization?

You can control which extensions can be installed in your organization by configuring the extensions.allowed application setting. If the setting is not configured, all extensions are allowed. If the setting is configured, all extensions not listed are blocked from installing.

Get more details about [configuring allowed extensions](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-extensions.md).

## Next steps

* [VS Code profiles](by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles.md): use different sets of extensions for different projects or workflows.
* [Extension runtime security](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-runtime-security.md): learn how to assess an extension before installing it.
* [Your first extension](by-subject/vscode-docs/api/vscode-docs-api-get-started-your-first-extension.md): create an extension if the Marketplace doesn't have what you need.
