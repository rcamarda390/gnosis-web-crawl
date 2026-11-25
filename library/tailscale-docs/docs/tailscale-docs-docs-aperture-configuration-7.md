---
title: "Aperture configuration reference: providers (cont. 5)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: providers (cont. 5)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-6.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-8.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: providers (cont. 5).

## providers (cont. 5)

| Value          | Behavior                                                                                                                                                                 |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| "" (default) | Inject the configured apikey on every request.                                                                                                                         |
| override     | Explicit form of the default. Inject the configured apikey. Requires a non-empty apikey, or the configuration fails to save.                                         |
| passthrough  | Forward the client's own Authorization or x-api-key header to the upstream unchanged. Fall back to the configured apikey only when the client sends no credential. |
| none         | Strip all upstream credentials, for providers that need none.                                                                                                            |

A passthrough provider with no configured apikey is passthrough-only. It serves only requests that carry a client credential. Its models still appear in the /v1/models endpoint, but Aperture hides them from the built-in chat UI, because server-originated chat requests carry no client credential. Configure a fallback apikey if you want the models available in the chat UI.

For a full walkthrough, including using subscription-plan OAuth tokens, refer to [Set up passthrough mode][docs-use-passthrough-mode].

#### How Aperture builds upstream URLs

Aperture appends the full incoming request path to the provider's baseurl to construct the upstream URL. For example, if baseurl is https://api.openai.com and a client sends POST /v1/chat/completions, the upstream URL is https://api.openai.com/v1/chat/completions.

## providers (cont. 6)

Set baseurl to the provider's API root. The /v1 segment belongs in the request path, not in baseurl. Aperture does not strip /v1 from baseurl before appending the path.

> Warning:
>
> If baseurl includes /v1, the upstream URL contains /v1/v1/.... The duplicated path can cause the upstream provider to return HTTP 405. Refer to [troubleshooting HTTP 405 errors][docs-aperture-troubleshoot-405] for resolution steps.

Exceptions: Amazon Bedrock requests have the /bedrock prefix stripped before forwarding. Gemini Enterprise Agent Platform requests have auto-fill placeholders replaced in the path. All other providers receive the incoming path unchanged.

For the correct baseurl for each supported provider, refer to the [provider matrix][docs-provider-matrix].

#### Model names

Aperture registers each entry in a provider's models list as a literal model ID. It does not expand wildcards in this list or verify that the upstream provider serves an ID. Use IDs or aliases supported by the provider, and use glob patterns in [grants][ar-grants] to control access to the configured models.

For valid model IDs, refer to the provider's documentation (for example, [Anthropic models][xt-anthropic-models] or [OpenAI models][xt-openai-models]) and the Aperture [provider setup guides][docs-aperture-set-up-providers].

Model alias destinations require explicit model IDs in the provider's models array, even if a wildcard covers them. Refer to [model alias destination requirements][docs-model-alias-destination-requirements].

#### Authorization types

Different providers require different authorization header formats. The authorization field supports bearer (default, used by OpenAI and most providers), x-api-key (Anthropic), and x-goog-api-key (Google Gemini). For the full authorization types table and provider-specific details, refer to [authorization types][docs-provider-authorization].

#### Provider compatibility
