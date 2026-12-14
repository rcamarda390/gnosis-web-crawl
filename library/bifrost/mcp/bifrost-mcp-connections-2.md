---
title: "Connections, States & Lifecycles: Connection states"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connections.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Connections, States & Lifecycles: Connection states."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-connections.md
  - by-subject/bifrost/mcp/bifrost-mcp-connections-3.md
---

# Connections, States & Lifecycles

> Source: https://docs.getbifrost.ai/mcp/connections.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Connections, States & Lifecycles: Connection states.

## Connection states

| State | Meaning | Self-heals? | Gates tool execution? | Applies to |
| - | - | - | - | - |
| healthy | Bifrost's own periodic connection check (ping/list_tools for sticky, list_tools for per-call) most recently succeeded. | — | No | All, including per-user clients (for them it reflects the admin tool discovery) |
| unstable | The periodic check most recently failed with a transient-classified error, or a per-call client's first tool discovery failed when it was added or verified. Purely informational: tool calls are still attempted normally regardless. Reflects only Bifrost's own health checks, never the outcome of real tool calls. | Yes, on the next successful check. A cause that does not clear by itself, such as a rejected static credential, needs the configuration fixed first | No | All, including per-user clients (for them it reflects the admin tool discovery) |
| needs_reauth | Server-level: the connection credential itself died with no way to silently recover (e.g. an OAuth refresh token rejected upstream) — a hard gate, tool calls are refused outright rather than attempted against a known-dead credential, and the periodic checker goes quiet on this client until a human reauthorizes. Per-user (per_user_oauth, per_user_headers, token_exchange): a response-only projection, computed at list-time, never stored in the runtime manager. It means the *retained admin discovery credential* needs repair — end-user credentials and tool calls keep working the whole time; only the periodic tool-list refresh pauses. Overlays onto both healthy and unstable runtime readings (it's a more actionable signal than either), but never onto disabled or pending_verification — those already carry a more specific, authoritative meaning of their own. | No — human action required either way | Server-level: yes. Per-user: no (only the discovery refresh pauses) | All except none |

## Connection states (cont. 1)

| State | Meaning | Self-heals? | Gates tool execution? | Applies to |
| - | - | - | - | - |
| pending_verification | Declared (typically via config.json) but the one-time auth/verification flow hasn't been completed by an admin yet. | No — needs the one-time verification | Yes, implicitly (nothing to call yet) | All auth types |
| disabled | An admin intentionally turned the client off. Configuration is preserved; connection and background workers are shut down. Authoritative — never silently overridden by a check result or the needs_reauth projection. | No — needs a manual re-enable | Yes | Sticky and per-call (server-level) |
| error | A data-consistency fallback used only when a client is registered in the config store but missing from the runtime manager entirely — a deeper anomaly than anything in the normal lifecycle, and never assigned by the connect/health-check machinery itself. | — | Yes | All (rare) |
| degraded | A read-time cluster aggregate, never a single node's own local state: multiple instances of a distributed deployment each currently hold a different self-reported state for the same client (e.g. one instance sees healthy while another currently sees unstable). Only meaningful for states that can genuinely vary per instance (healthy, unstable, pending_verification); needs_reauth/disabled are config-sourced facts expected to already agree everywhere, so disagreement there is a propagation problem, not something this value covers. Never appears in a single-instance deployment. | Depends on the underlying disagreement resolving | — | Cluster deployments only |

## Connection states (cont. 2)

> [!NOTE]
>
> pending_tools and a bare connected/disconnected naming existed in older versions of this doc set — the current state names are exactly the seven above. If you see connected, disconnected, connecting, or pending_tools referenced anywhere else in these docs, that's stale and maps to healthy, unstable, (nothing — was never a real state), and (removed — an empty healthy tool map already communicates the same thing) respectively.
