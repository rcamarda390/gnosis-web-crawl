---
title: "Configure agent hooks in Visual Studio Code: Security considerations"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Configure agent hooks in Visual Studio Code: Security considerations."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks-6.md
---

# Configure agent hooks in Visual Studio Code

> Source: https://code.visualstudio.com/docs/agent-customization/hooks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure agent hooks in Visual Studio Code: Security considerations.

## Security considerations

> [!CAUTION]
> Hook configuration and scripts are executable code. Review them before use, including hooks bundled in plugins or stored in a shared repository.

* Validate event input before using it. Do not interpolate untrusted tool arguments into a shell command.
* Give scripts only the filesystem and network access they need. A hook's cwd or env does not widen sandbox access.
* Keep credentials out of configuration, scripts, output, logs, and agent context.
* Protect the configuration and scripts against unintended changes.
* Verify source restrictions, failure behavior, and event coverage in each destination. Hooks and instructions are not substitutes for enforced permissions, sandboxing, or enterprise controls.

## Related resources

* [Migrate hooks to the Copilot harness](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md)
* [GitHub Copilot hooks reference](https://docs.github.com/en/copilot/reference/hooks-reference)
* [Security considerations for AI agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md)
