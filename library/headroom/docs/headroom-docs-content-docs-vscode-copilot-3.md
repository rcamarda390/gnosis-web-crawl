---
title: "VS Code Copilot Integration: Verification and troubleshooting"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/vscode-copilot.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use VS Code Copilot Integration: Verification and troubleshooting."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-vscode-copilot.md
  - by-subject/headroom/docs/headroom-docs-content-docs-vscode-copilot-2.md
---

# VS Code Copilot Integration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/vscode-copilot.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use VS Code Copilot Integration: Verification and troubleshooting.

## Verification and troubleshooting

- headroom copilot-auth status should report logged in.
- http://127.0.0.1:8787/health should be healthy while the wrapper runs.
- The health payload's OpenAI upstream should be the Copilot API endpoint.
- Select several native models and confirm Headroom metrics show each request.
- If a model is unavailable, verify the Copilot account entitlement; Headroom
  does not add or rename models.
- If connection is refused, keep the wrapper running and check loopback/remote
  port reachability.
- If Headroom records no requests while Copilot keeps working, the window is
  probably using a VS Code profile with its own settings. wrap vscode warns
  about each such profile and prints the --settings-file path to configure it.
- If only some chats are missing, they are running on the Copilot harness: start
  a new chat, and set chat.defaultToCopilotHarness and
  chat.editor.preferCopilotHarness to false if you had set them to true.
- Use --port 8788 when the default port is occupied; settings update safely.
- If Headroom refuses settings, repair the reported JSONC/marker conflict or use
  --no-configure and apply the printed settings manually.
