---
title: "VS Code Copilot Integration"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/vscode-copilot.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use VS Code Copilot Integration."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-vscode-copilot-2.md
---

# VS Code Copilot Integration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/vscode-copilot.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use VS Code Copilot Integration.

Headroom integrates below VS Code's native Copilot model picker. It overrides the
Copilot API proxy endpoint, not the model: if the user selects GPT-5.5, a GPT-5.6
variant, Claude Sonnet, Claude Opus, or another Copilot model, the same model ID
travels through Headroom to GitHub's Copilot API.

No Headroom model appears in the picker. Headroom does not patch the built-in
extension, terminate TLS, or edit Codex configuration.

## Requirements

- Current stable VS Code with GitHub Copilot enabled and signed in
- A GitHub account with Copilot access
- Headroom with proxy dependencies: pip install "headroom-ai[proxy]"
- Loopback access to 127.0.0.1 from the VS Code extension host

## One-time authentication

VS Code keeps its Copilot token in extension secret storage. Headroom deliberately
does not read or modify that encrypted store, so authorize Headroom separately:

```bash
headroom copilot-auth login
```

Open the printed GitHub device URL, enter the code, and approve it. Headroom saves
the reusable OAuth credential in its own auth file with user-only permissions.
At launch it exchanges that credential for a short-lived Copilot API token; that
token remains in the proxy process and is never written to VS Code settings.

## Start

Run from the project whose savings should receive attribution:

```bash
headroom wrap vscode
```

The command:

1. validates Copilot subscription access and resolves the account API endpoint;
2. starts Headroom on 127.0.0.1:8787 with the short-lived upstream token;
3. adds a marker-owned block to VS Code user settings containing
   github.copilot.advanced.debug.overrideProxyUrl (inline completions) and
   github.copilot.advanced.debug.overrideCapiUrl (chat), plus
   chat.defaultToCopilotHarness and chat.editor.preferCopilotHarness set to
   false so new chats stay on VS Code's Local harness;
4. keeps running until Ctrl+C so the local proxy is available to VS Code.

Continue using Copilot's normal model picker. The request body—and therefore the
selected model—is not rewritten by the VS Code integration.

## What is routed

The shipped Copilot extension resolves both its chat/agent endpoint and its
completions-core endpoint through the proxy override. This covers native model
selection without registering duplicate models. Some ancillary Copilot services
(telemetry, GitHub API calls, MCP, embeddings, model discovery, cloud agents) use
separate endpoints and are intentionally not redirected.

```text
Copilot UI: user selects model M
  -> native Copilot request with model M
  -> http://127.0.0.1:8787/p/<project>/<native Copilot path>
  -> Headroom compression, cache alignment, metrics, attribution
  -> authenticated GitHub Copilot API, still with model M
  -> response from model M
```

## Chat harness

A chat running on VS Code's Copilot harness (Agent Host) ignores the endpoint
overrides and bypasses Headroom, so the managed block keeps new chats on the
Local harness. A chat keeps the engine it started with: start a new chat after
running headroom wrap vscode. If you already set either harness setting
yourself, Headroom leaves your value alone and warns when it is true.

## Safe settings lifecycle

Headroom edits only a marked block in VS Code's settings.json. Existing JSONC
comments, formatting, trailing commas, and unrelated settings remain byte-for-byte
unchanged. Headroom refuses malformed files, incomplete markers, or a pre-existing
unmanaged Copilot endpoint override instead of overwriting them.

| Platform | Stable VS Code user settings |
|---|---|
| macOS | ~/Library/Application Support/Code/User/settings.json |
| Windows | %APPDATA%\\Code\\User\\settings.json |
| Linux | ${XDG_CONFIG_HOME:-~/.config}/Code/User/settings.json |

For Insiders, VSCodium, portable installations, a custom --user-data-dir, or a
remote extension host, provide the exact user settings file:

```bash
headroom wrap vscode --settings-file /path/to/User/settings.json
```

Use --no-configure to print the settings without editing a file.
