---
title: "Configuration: Cost-aware model routing"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Configuration: Cost-aware model routing."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration.md
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration-9.md
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration-11.md
---

# Configuration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Configuration: Cost-aware model routing.

## Cost-aware model routing

Complementary to content compression, Headroom can rewrite the upstream model per request to stretch quota and control spend, for example by sending small, tool-free requests to a cheaper model. Routing is opt-in and disabled by default, so behavior is unchanged unless you configure it.

Enable it with HEADROOM_MODEL_ROUTER_ENABLED=1 and declare ordered rules in HEADROOM_MODEL_ROUTES (a JSON array). The router evaluates rules top to bottom and the first rule whose conditions all match wins; every decision is logged with a reason so routing stays observable. Each rule object supports:

| Field | Type | Meaning |
|-------|------|---------|
| to_model | string (required) | Model to route to when the rule matches. |
| max_input_tokens | integer | Match only when the estimated input size is at or below this. |
| min_input_tokens | integer | Match only when the estimated input size is at or above this. |
| max_output_tokens | integer | Match only when the request's own max_tokens is at or below this. A request without max_tokens does not match. |
| require_no_tools | boolean | Match only when the request declares no tools (a proxy for low-risk work). |
| from_models | list of strings | Restrict the rule to these source models. Omit for any source model. |
| name | string | Label surfaced in the decision log. |

```bash
export HEADROOM_MODEL_ROUTER_ENABLED=1
export HEADROOM_MODEL_ROUTES='[
  {"name": "small-no-tools", "max_input_tokens": 4000, "require_no_tools": true,
   "from_models": ["claude-sonnet-4-6"], "to_model": "claude-haiku-4-5"}
]'
```

Notes:

## Cost-aware model routing (cont. 1)

- Combine max_input_tokens with max_output_tokens to downshift only turns that are cheap on both sides: a tiny prompt that asks for a long answer (a large max_tokens) stays on the original model.
- Input size is a fast, tokenizer-free estimate over the messages, tools, and top-level system prompt, meant for tier selection rather than exact accounting.
- A malformed rule fails open: it is skipped (never silently widened), and the rest of the rules still apply.
- Routing is skipped for byte-faithful passthrough requests (x-headroom-bypass: true or x-headroom-mode: passthrough), so those are never model-rewritten.
- Routing currently applies on the Anthropic /v1/messages path.

## Session Beta Header Tracking

When running as a proxy, Headroom maintains a per-session union of anthropic-beta (and OpenAI-Beta) tokens via SessionBetaTracker. The session key is derived from the x-headroom-session-id header if present, otherwise from md5(model + system_prompt[:500])[:16] — stable across turns of the same conversation.

Why: clients such as Claude Code and Codex CLI may drop a beta token between consecutive turns. Because anthropic-beta is part of the request bytes that determine the upstream prefix-cache key, a dropped token would bust the cache mid-conversation. The tracker re-injects any token seen earlier in the session so the cache key stays stable.

Trade-off: once the proxy has seen a beta token in a session it will continue re-sending it for the rest of that session, even if the client stops including it. Stopping the token on the client side alone is not sufficient — the proxy re-injects it. Set HEADROOM_BETA_HEADER_STICKY=disabled to pass the client's anthropic-beta value verbatim and bypass this accumulation.

```bash
# Disable sticky beta re-echo
export HEADROOM_BETA_HEADER_STICKY=disabled
headroom proxy ...
```

Note: disabling sticky mode may reduce prefix-cache hit rates for clients that legitimately drop-and-re-add beta tokens across turns.

## Filesystem Contract

Headroom resolves every on-disk resource through a two-root model
(HEADROOM_CONFIG_DIR + HEADROOM_WORKSPACE_DIR) with additive
precedence rules: explicit argument > per-resource env var > derived
from canonical root > default. Every legacy env var continues to work
unchanged.

See the [Filesystem Contract](https://github.com/docs/filesystem-contract)
page for the full bucket table, plugin-author guidance, and the Docker
naming overlap note (HEADROOM_WORKSPACE is *not* the same as
HEADROOM_WORKSPACE_DIR).
