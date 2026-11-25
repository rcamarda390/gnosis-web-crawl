---
title: "Aperture configuration reference: Hook grants (cont. 6)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: Hook grants (cont. 6)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-19.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-21.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: Hook grants (cont. 6).

## Hook grants (cont. 6)

```json
{
  "metadata": {
    "login_name": "alice@example.com",
    "...": "...",
    "quotas": {
      "daily:alice@example.com": {
        "current": 7250000000,
        "capacity": 10000000000,
        "rate": "$5.00/day"
      }
    }
  }
}
```

Values for current and capacity are in nanodollars (1 dollar = 1,000,000,000 nanodollars).

The estimated_cost, quotas, grants, raw_responses, and revisions types are available only to entire_request and tool_call_entire_request hooks. pre_request and pre_response hooks don't receive them.

#### Hook metadata

Every hook call automatically includes a metadata object with request context, whatever the send array lists:

```json
{
  "metadata": {
    "login_name": "user@example.com",
    "user_agent": "curl/8.0",
    "url": "/v1/chat/completions",
    "model": "gpt-5.5",
    "provider": "openai",
    "tailnet_name": "example.com",
    "stable_node_id": "n12345",
    "request_id": "abc123",
    "session_id": "1a2b3c4d5e6f7890",
    "stage": "pre_response",
    "events": ["pre_response", "tool_call_pre_response"]
  }
}
```

The stage field names the stage that's calling the hook: pre_request, pre_response (for both pre_response and tool_call_pre_response), or post_complete (for entire_request and tool_call_entire_request). The events field lists the hook's subscribed events that this call serves, so one endpoint can tell its calls apart. For example, a hook subscribed to both pre_response events receives both in one call for a response that contains tool calls.

Every hook call includes metadata.session_id, at every stage, including pre_request and pre_response. The session ID identifies the agent session that sent the request, such as one Claude Code task or one Chat conversation. It has the same value for every hook call in that session: across stages, across the windows of a streamed response, and across requests. A hook that modifies the request body doesn't change it.

## Hook grants (cont. 7)

Use session_id to correlate calls from one session, and request_id to correlate the stages of one request. The same ID appears in the Session ID field of a request on the [Logs][docs-aperture-dashboard-admin-logs] page. How Aperture identifies a session depends on the client. For details, refer to [session tracking][docs-aperture-session-tracking]. When Aperture can't identify a session, it generates a random ID, so that request's session_id matches no other request. Treat the value as an opaque string.

#### Hook grant example

The following example sends tool call data and cost estimates to an audit service for all requests from a specific user:

```json
{
  "grants": [
    {
      "src": ["developer@company.com"],
      "app": {
        "tailscale.com/cap/aperture": [
          {
            "models": "anthropic/**",
            "send_hooks": [
              {
                "name": "my-webhook",
                "events": ["tool_call_entire_request"],
                "send": ["tools", "user_message", "estimated_cost"],
              },
            ],
          },
          {
            "models": "openai/**",
            "send_hooks": [
              {
                "name": "my-webhook",
                "events": ["tool_call_entire_request"],
                "send": ["tools", "user_message", "estimated_cost"],
              },
            ],
          },
        ],
      },
    },
  ]
}
```

\[Missing snippet: aperture\_grant\_dst\_note.mdx]

#### Hook response format

Synchronous hooks (pre_request, pre_response, and tool_call_pre_response) must return a JSON response that tells Aperture how to handle the request or response. A reply of null, an empty action, or an unknown action counts as allow. Asynchronous hooks (entire_request, tool_call_entire_request) ignore the response body. Any valid JSON (including {}) is enough.

##### pre_request replies
