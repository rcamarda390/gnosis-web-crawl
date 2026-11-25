---
title: "Troubleshoot source control: Collect trace logs"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Troubleshoot source control: Collect trace logs."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-troubleshooting.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-troubleshooting-3.md
---

# Troubleshoot source control

> Source: https://code.visualstudio.com/docs/sourcecontrol/troubleshooting.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Troubleshoot source control: Collect trace logs.

## Collect trace logs

Enable trace logging when the regular Git output doesn't contain enough information:

1. Open the Git Output window.

1. Select the gear icon in the Output panel header.

1. Select Trace.

Screenshot showing the trace log level selected in the Git Output window.

1. Reproduce the problem and review the new log entries.

Trace logs can contain repository paths, remote URLs, branch names, and other development information. Review the output and remove sensitive information before you share it.

## Next steps

* [Choose a remote operation](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md) to fetch, pull, or push without unintended synchronization.
* [Source control FAQ](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-faq.md) answers product support and compatibility questions.
* [Git documentation](https://git-scm.com/doc) provides reference details for Git commands and configuration.
