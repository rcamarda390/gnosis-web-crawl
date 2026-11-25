---
title: "Troubleshooting Aperture: HTTP 429 rate limit errors"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Troubleshooting Aperture: HTTP 429 rate limit errors."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting-6.md
---

# Troubleshooting Aperture

> Source: https://tailscale.com/docs/aperture/troubleshooting.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting Aperture: HTTP 429 rate limit errors.

## HTTP 429 rate limit errors

If you receive an HTTP 429 rate limit error when you expect to have access, a quota in the Aperture configuration is likely misconfigured. If Aperture cannot parse a quota configuration, it rejects all requests matching that quota with a 429 error. Common causes include a typo in the quota bucket name, an invalid quota value, or a quota limit set to zero.

Check the Aperture configuration for misspelled quota bucket names and invalid values, then correct them. Refer to the [quota configuration topic][docs-aperture-quotas] for the expected syntax. If you do not need custom quotas, remove the quota field entirely to use the default settings. For steps to check and refill budgets, refer to [check and refill budgets][docs-monitor-quota-balances].

## Intermittent failures with Mullvad exit nodes

If you experience intermittent 403 errors or connection failures when accessing Aperture while a Mullvad exit node is active, the cause is an IP address range collision. Tailscale assigns device addresses from the CGNAT range 100.64.0.0/10, and Mullvad also uses addresses in this range. When a Mullvad exit node is active, traffic destined for Tailscale addresses can be misrouted through Mullvad, causing grant evaluation failures that are indistinguishable from [grant permission issues][ar-http-403].

To confirm this is the cause, disconnect from the Mullvad exit node and retry the connection. If the errors stop, use [Tailscale exit nodes][docs-exit-nodes] instead, or exclude the Tailscale interface from Mullvad's routing configuration if your Mullvad client supports split tunneling.

## HTTP 405 error from upstream provider

If every request returns HTTP 405 Method Not Allowed from the upstream provider, the provider's baseurl likely includes a path segment, typically /v1, that duplicates a segment in the request path. Aperture appends the full incoming request path to baseurl, so a baseurl like https://ai-gateway.vercel.sh/v1 produces an upstream URL of https://ai-gateway.vercel.sh/v1/v1/chat/completions.

To resolve this issue, remove the path segment from baseurl. For cloud providers, baseurl should be the API root without /v1. For example, use https://api.openai.com instead of https://api.openai.com/v1. Refer to the [provider matrix][docs-provider-compatibility] for the correct baseurl for each provider. For details on how Aperture constructs upstream URLs, refer to [how Aperture builds upstream URLs][docs-aperture-url-construction].

## HTTP 404 on /v1/responses or /v1/messages

If requests to /v1/responses or /v1/messages return HTTP 404 but /v1/chat/completions works, the provider's compatibility block does not include the corresponding flag. When compatibility is omitted entirely, only openai_chat is enabled by default. The openai_responses and anthropic_messages flags must be set explicitly.

To resolve this issue, add the appropriate flag to the provider's compatibility block:

```json
{
  "compatibility": {
    "openai_chat": true,
    "openai_responses": true,
    "anthropic_messages": true
  }
}
```

Set openai_responses to true to enable the /v1/responses endpoint, or anthropic_messages to true to enable /v1/messages. Refer to the [compatibility flags topic][docs-provider-compatibility-flags] for the full list of flags.

## Connector validation errors

If Aperture rejects a configuration save with a connector error, check the connector definition. The following table lists common validation errors and their causes:
