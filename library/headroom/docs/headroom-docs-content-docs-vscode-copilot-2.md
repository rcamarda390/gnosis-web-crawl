---
title: "VS Code Copilot Integration: Model coverage"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/vscode-copilot.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use VS Code Copilot Integration: Model coverage."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-vscode-copilot.md
  - by-subject/headroom/docs/headroom-docs-content-docs-vscode-copilot-3.md
---

# VS Code Copilot Integration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/vscode-copilot.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use VS Code Copilot Integration: Model coverage.

## Model coverage

There is no static Headroom model list. Availability stays controlled by Copilot
and the signed-in account. To validate a model, select it in VS Code and send a
short prompt; Headroom forwards the model identifier unchanged. This naturally
covers newly added Copilot models without a Headroom release.

The newest Copilot models may use the OpenAI Responses API instead of the legacy
Chat Completions API. Headroom proxies both routes. Do not treat a model's
unsupported_api_for_model response from /chat/completions as a proxy failure;
VS Code uses the endpoint supported by that model.

Live verification on August 27, 2026 confirmed successful responses through
Headroom's /responses route for each of these requested model IDs:

- gpt-5.5
- gpt-5.6-luna
- gpt-5.6-sol
- gpt-5.6-terra

Headroom retained each requested model alias. GitHub may identify the resolved
snapshot in response metadata (for example, a request for gpt-5.5 returned
gpt-5.5-2026-04-23). Model availability remains subject to the signed-in user's
Copilot plan and organization policy.

The proxy supports the native Copilot OpenAI-compatible request paths used by
GPT and Claude models. Inline completions retain the editor's own ghu_ OAuth
bearer and native integration metadata on the completions host, including an
operator-configured gateway with a base-path prefix. Headroom does not replace
that editor identity with the proxy operator's Copilot seat or add chat-specific
headers. Chat and Responses retain their existing managed Copilot API-token
policy; a raw OAuth bearer on those routes does not gain the inline exception.

A configured base path is removed only for the same scheme and authority, at a
complete path-segment boundary. Other recognized completions endpoints keep
their native /v1 paths.

The inline auth branch logs only the credential kind (ghu_***), not the
editor's OAuth token. Case variants of unrelated provider API-key headers are
removed before any Copilot auth branch forwards the request.

## Stop and undo

Press Ctrl+C to stop the session proxy. The VS Code endpoint setting remains so
future headroom wrap vscode runs need no reconfiguration; while the proxy is
stopped, Copilot requests will fail closed instead of bypassing Headroom.

Remove only Headroom's settings block with:

```bash
headroom unwrap vscode
```

Use the same --settings-file override used during setup. Other VS Code and
Copilot settings are preserved.

## Remote development

Copilot may run in the local or remote extension host depending on the workspace.
For Dev Containers, SSH, or WSL, 127.0.0.1 must refer to the host running
Headroom. Run Headroom in that environment or forward the chosen port. Portable,
remote, and profile-specific settings should use --settings-file explicitly.

## Enterprise

GitHub.com Enterprise Cloud normally requires no override. Copilot Business and
Enterprise seats are routed to the host GitHub advertises during token exchange
(api.business.githubcopilot.com or api.enterprise.githubcopilot.com), which is
the host GitHub's own clients use. This matters on networks that follow GitHub's
[subscription-based network routing](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-access/manage-network-access):
their firewall allows only the plan host, and the generic api.githubcopilot.com
is blocked. If the plan host rejects a model the generic host serves, set
GITHUB_COPILOT_USE_ADVERTISED_HOST=0 to route through the generic host again.
An explicit GITHUB_COPILOT_API_URL still wins over both.

For GitHub Enterprise Server/custom domains, set GITHUB_COPILOT_ENTERPRISE_URL
or GITHUB_COPILOT_ENTERPRISE_DOMAIN before both copilot-auth login and
wrap vscode.
