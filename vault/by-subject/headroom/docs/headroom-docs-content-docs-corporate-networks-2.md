---
title: "Corporate Networks (Zscaler, Netskope, TLS Inspection): HTTP proxies"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/corporate-networks.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Corporate Networks (Zscaler, Netskope, TLS Inspection): HTTP proxies."
relates_to: ["headroom-docs-content-docs-corporate-networks"]
---

# Corporate Networks (Zscaler, Netskope, TLS Inspection)

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/corporate-networks.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Corporate Networks (Zscaler, Netskope, TLS Inspection): HTTP proxies.

## HTTP proxies

If your company uses an explicit proxy (`HTTPS_PROXY` set, or a PAC file), Headroom's upstream calls go through it. The agent's calls **to** Headroom must not: they target `127.0.0.1`, which the corporate proxy cannot reach. `headroom wrap` adds `127.0.0.1,localhost,::1` to `NO_PROXY` for the processes it launches; if you start the agent yourself, set:

```bash
export NO_PROXY="$NO_PROXY,127.0.0.1,localhost,::1"
```

PAC files are not evaluated by Python. Export the proxy the PAC file resolves to as `HTTPS_PROXY`.

## What to ask IT for

Headroom runs on the developer's machine and talks to the same services the AI tools already use, plus two download hosts:

| Domain | Used for | Required |
|---|---|---|
| `api.anthropic.com` | Claude / Claude Code | yes, for Anthropic |
| `api.openai.com`, `chatgpt.com` | OpenAI API, Codex | yes, for OpenAI / Codex |
| `api.githubcopilot.com`, `api.github.com` | GitHub Copilot | for Copilot |
| `huggingface.co` and the storage hosts it redirects to (`cdn-lfs.hf.co`, `cas-bridge.xethub.hf.co`) | Compression models (downloaded once) | recommended |
| `openaipublic.blob.core.windows.net` | Tokenizer vocabulary (downloaded once) | recommended |

Things that help:

- **Deploy the inspection root to the OS store.** This is enough for Headroom; no per-app certificate work is needed.
- **Do not route these domains to "Caution" or "Isolate".** An API client cannot click through an interstitial page; it sees HTML where it expected JSON.
- **Streaming:** some gateways buffer server-sent events while inspecting them, so responses arrive in bursts or time out. If users see stalled streams, exempt the provider domains from inspection or DLP buffering.
- **Please don't exempt `python` as a process** (for example Zscaler's process-based bypass). Headroom does not need it once the root is trusted, and it would exempt every Python program on the machine.

If your company uses Anthropic **tenant restrictions**, those require inspection of `api.anthropic.com` to stay on. That works with Headroom as long as the root is trusted.

## Model downloads when huggingface.co is blocked

Headroom degrades instead of failing: without the compression model it falls back to rule-based compression, and without the tokenizer vocabulary it estimates token counts. To keep ML compression on a locked-down network, point Headroom at an internal Hugging Face mirror (Artifactory, Nexus):

```bash
export HF_ENDPOINT=https://artifactory.example.com/api/huggingface/huggingface
```

Or pre-populate `~/.cache/huggingface` from a machine that has access.
