---
title: "Troubleshooting: Claude Code context window is larger through the proxy (cont. 1)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/troubleshooting.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Troubleshooting: Claude Code context window is larger through the proxy (cont. 1)."
relates_to: ["headroom-docs-content-docs-troubleshooting", "headroom-docs-content-docs-troubleshooting-2", "headroom-docs-content-docs-troubleshooting-4"]
---

# Troubleshooting

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/troubleshooting.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Troubleshooting: Claude Code context window is larger through the proxy (cont. 1).

## Claude Code context window is larger through the proxy (cont. 1)

See [issue #746](https://github.com/headroomlabs-ai/headroom/issues/746) for the full analysis.

<Callout type="warning" title="Claude Code VSCode extension caveat">
  Anthropic's VSCode extension webview does not currently render the deferred-tool
  content blocks that `ENABLE_TOOL_SEARCH=true` enables through Headroom. Tool
  results can show up as `unsupported content type` in the extension even though
  the standalone `claude` CLI works correctly. If you use Claude Code inside
  VSCode, set `ENABLE_TOOL_SEARCH=false` for that target and restart the Headroom
  deployment. See [issue #2028](https://github.com/headroomlabs-ai/headroom/issues/2028).
</Callout>

## Remote Control unavailable through custom ANTHROPIC_BASE_URL

**Symptom**: When Claude Code runs with `ANTHROPIC_BASE_URL` set to a custom host (for example, Headroom), the Remote Control menu is absent. Invoking `/remote-control` reports `Remote Control is only available when using Claude via api.anthropic.com`.

**Cause**: A client-side gate, evaluated before any traffic reaches Headroom. Claude Code v2.1.196+ parses `ANTHROPIC_BASE_URL` and compares the host against `api.anthropic.com` exactly, so a loopback address fails it. The check is satisfied by any one of:

- `ANTHROPIC_BASE_URL` unset, or naming `api.anthropic.com` as its host, or
- `ANTHROPIC_UNIX_SOCKET` pointing at a Unix domain socket — but see [below](#why-the-unix-socket-route-does-not-help): it passes this check and fails a different one.

Note that Remote Control does **not** honor `_CLAUDE_CODE_ASSUME_FIRST_PARTY_BASE_URL`, the flag that re-enables the 1M window and on-demand tool loading — it reads the base URL directly. Headroom cannot re-enable Remote Control from the server side the way `--1m` restores the `context-1m` beta header, because the eligibility decision and the bridge connection both happen in the client.

**Fix**: Launch Claude directly, without `ANTHROPIC_BASE_URL`, for sessions that need Remote Control, and use Headroom for the rest.

## Why the Unix socket route does not help

`ANTHROPIC_UNIX_SOCKET` satisfies the host check above, so it looks like a way to keep a first-party base URL while routing through Headroom. It does not work, and the reason is worth recording so nobody re-derives it.

That variable is reserved for `claude ssh`, where the process on the other end of the socket supplies credentials. Claude Code 2.1.198 carries the diagnostic verbatim:

```
ANTHROPIC_UNIX_SOCKET is set (claude ssh remote), and the local proxy is API-key-authed.
```

Setting it therefore makes Claude Code classify the session as API-key auth. Remote Control separately requires *claude.ai subscription* auth — the binary's eligibility messages include `Remote Control requires claude.ai subscription auth.` — so the one variable opens the host gate and closes the subscription gate at the same time.

Confirmed on Linux against Claude Code 2.1.198 with `headroom proxy --uds` and no API key set. The session starts with:

```
⚠ claude.ai connectors are disabled because ANTHROPIC_API_KEY or another auth source is set
  and takes precedence over your claude.ai login
```

sends `Not logged in · Please run /login`, and after a successful subscription login still fails inside the SDK, because nothing ever attached a credential:

```
API invalid_api_key: Could not resolve authentication method. Expected one of apiKey,
authToken, credentials, config, or profile to be set.
```

No proxy-side change can repair this: the eligibility decision happens in the client before any request is made.

**What remains**: a transport that leaves `ANTHROPIC_BASE_URL` unset and does not set `ANTHROPIC_UNIX_SOCKET` — an `HTTPS_PROXY` CONNECT/MITM front end with a locally-generated CA trusted through `NODE_EXTRA_CA_CERTS`. That keeps the host genuinely `api.anthropic.com` and leaves subscription auth untouched. It is tracked on [issue #1779](https://github.com/headroomlabs-ai/headroom/issues/1779); `headroom proxy --uds` is still useful as a transport, just not for this.
