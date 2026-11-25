---
title: "Troubleshooting: Claude Code context window is larger through the proxy"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/troubleshooting.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Troubleshooting: Claude Code context window is larger through the proxy."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-troubleshooting.md
  - by-subject/headroom/docs/headroom-docs-content-docs-troubleshooting-2.md
  - by-subject/headroom/docs/headroom-docs-content-docs-troubleshooting-4.md
---

# Troubleshooting

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/troubleshooting.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Troubleshooting: Claude Code context window is larger through the proxy.

## Claude Code context window is larger through the proxy

Symptom: After pointing Claude Code at Headroom (ANTHROPIC_BASE_URL), /context all
shows more tokens used than a direct session — the "System tools" and "MCP tools"
lines grow by tens of thousands of tokens, before you send any message.

Cause: Claude Code normally defers most tool schemas behind its server-side
Tool Search Tool (it sends only tool *names* and loads full schemas on demand).
It enables this only when it believes it is talking directly to api.anthropic.com.
The moment ANTHROPIC_BASE_URL is a custom host, Claude Code can't assume the endpoint
supports the feature, so it falls back to eagerly materializing every tool schema
into the local context window. This is a Claude Code client-side decision made before
the request reaches the proxy — no proxy header can reverse it.

Solution: set ENABLE_TOOL_SEARCH so Claude Code keeps deferring tools through the
proxy. The proxy forwards the tool_reference blocks correctly, so deferral works
end-to-end (both streaming and non-streaming, subscription and API-key auth).

```bash
# Easiest: `headroom wrap claude` sets ENABLE_TOOL_SEARCH=true automatically.
headroom wrap claude

# Choose the mode (true = always defer, the default; auto / auto:N = defer only
# when tool definitions exceed N% of the budget; false = off):
headroom wrap claude --tool-search auto

# Running `claude` manually instead of via wrap? Set it yourself:
ENABLE_TOOL_SEARCH=true ANTHROPIC_BASE_URL=http://localhost:8787 claude
```

Verify (before / after) with /context all in a fresh session, no messages sent:

| Section | Eager (no ENABLE_TOOL_SEARCH) | Deferred (ENABLE_TOOL_SEARCH=true) |
| --- | --- | --- |
| System tools | fully materialized | deferred subset |
| MCP tools | every tool shows a token cost | (loaded on-demand), 0 tokens |

When deferral is off, the proxy log also prints a one-time hint naming the fix.

See [issue #746](https://github.com/headroomlabs-ai/headroom/issues/746) for the full analysis.

## Claude Code context window is larger through the proxy (cont. 1)

Claude Code VSCode extension caveat

  Anthropic's VSCode extension webview does not currently render the deferred-tool
  content blocks that ENABLE_TOOL_SEARCH=true enables through Headroom. Tool
  results can show up as unsupported content type in the extension even though
  the standalone claude CLI works correctly. If you use Claude Code inside
  VSCode, set ENABLE_TOOL_SEARCH=false for that target and restart the Headroom
  deployment. See [issue #2028](https://github.com/headroomlabs-ai/headroom/issues/2028).

## Remote Control unavailable through custom ANTHROPIC_BASE_URL

Symptom: When Claude Code runs with ANTHROPIC_BASE_URL set to a custom host (for example, Headroom), the Remote Control menu is absent. Invoking /remote-control reports Remote Control is only available when using Claude via api.anthropic.com.

Cause: A client-side gate, evaluated before any traffic reaches Headroom. Claude Code v2.1.196+ parses ANTHROPIC_BASE_URL and compares the host against api.anthropic.com exactly, so a loopback address fails it. The check is satisfied by any one of:

- ANTHROPIC_BASE_URL unset, or naming api.anthropic.com as its host, or
- ANTHROPIC_UNIX_SOCKET pointing at a Unix domain socket — but see below: it passes this check and fails a different one.

Note that Remote Control does not honor _CLAUDE_CODE_ASSUME_FIRST_PARTY_BASE_URL, the flag that re-enables the 1M window and on-demand tool loading — it reads the base URL directly. Headroom cannot re-enable Remote Control from the server side the way --1m restores the context-1m beta header, because the eligibility decision and the bridge connection both happen in the client.

Fix: Either launch Claude directly, without ANTHROPIC_BASE_URL, for sessions that need Remote Control and use Headroom for the rest, or keep both with the HTTPS proxy route below.
