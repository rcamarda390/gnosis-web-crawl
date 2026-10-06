---
title: "VS Code Copilot Integration: Model coverage"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/vscode-copilot.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use VS Code Copilot Integration: Model coverage."
relates_to: ["headroom-docs-content-docs-vscode-copilot"]
---

# VS Code Copilot Integration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/vscode-copilot.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use VS Code Copilot Integration: Model coverage.

## Model coverage

There is no static Headroom model list. Availability stays controlled by Copilot
and the signed-in account. To validate a model, select it in VS Code and send a
short prompt; Headroom forwards the model identifier unchanged. This naturally
covers newly added Copilot models without a Headroom release.

The newest Copilot models may use the OpenAI Responses API instead of the legacy
Chat Completions API. Headroom proxies both routes. Do not treat a model's
`unsupported_api_for_model` response from `/chat/completions` as a proxy failure;
VS Code uses the endpoint supported by that model.

Live verification on August 27, 2026 confirmed successful responses through
Headroom's `/responses` route for each of these requested model IDs:

- `gpt-5.5`
- `gpt-5.6-luna`
- `gpt-5.6-sol`
- `gpt-5.6-terra`

Headroom retained each requested model alias. GitHub may identify the resolved
snapshot in response metadata (for example, a request for `gpt-5.5` returned
`gpt-5.5-2026-04-23`). Model availability remains subject to the signed-in user's
Copilot plan and organization policy.

The proxy supports the native Copilot OpenAI-compatible request paths used by
GPT and Claude models. Headroom's upstream auth hook replaces local client auth
with the current Copilot API token on every Copilot-bound request.

## Stop and undo

Press `Ctrl+C` to stop the session proxy. The VS Code endpoint setting remains so
future `headroom wrap vscode` runs need no reconfiguration; while the proxy is
stopped, Copilot requests will fail closed instead of bypassing Headroom.

Remove only Headroom's settings block with:

```bash
headroom unwrap vscode
```

Use the same `--settings-file` override used during setup. Other VS Code and
Copilot settings are preserved.

## Remote development

Copilot may run in the local or remote extension host depending on the workspace.
For Dev Containers, SSH, or WSL, `127.0.0.1` must refer to the host running
Headroom. Run Headroom in that environment or forward the chosen port. Portable,
remote, and profile-specific settings should use `--settings-file` explicitly.

## Enterprise

GitHub.com Enterprise Cloud normally requires no override; Headroom uses the API
URL advertised during token exchange. For GitHub Enterprise Server/custom domains,
set `GITHUB_COPILOT_ENTERPRISE_URL` or `GITHUB_COPILOT_ENTERPRISE_DOMAIN` before
both `copilot-auth login` and `wrap vscode`.

## Verification and troubleshooting

- `headroom copilot-auth status` should report `logged in`.
- `http://127.0.0.1:8787/health` should be healthy while the wrapper runs.
- The health payload's OpenAI upstream should be the Copilot API endpoint.
- Select several native models and confirm Headroom metrics show each request.
- If a model is unavailable, verify the Copilot account entitlement; Headroom
  does not add or rename models.
- If connection is refused, keep the wrapper running and check loopback/remote
  port reachability.
- If Headroom records no requests while Copilot keeps working, the window is
  probably using a VS Code profile with its own settings. `wrap vscode` warns
  about each such profile and prints the `--settings-file` path to configure it.
- Use `--port 8788` when the default port is occupied; settings update safely.
- If Headroom refuses settings, repair the reported JSONC/marker conflict or use
  `--no-configure` and apply the printed settings manually.
