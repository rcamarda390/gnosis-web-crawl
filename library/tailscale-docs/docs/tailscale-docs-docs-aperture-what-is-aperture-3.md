---
title: "What is Aperture?: Limitations"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/what-is-aperture.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use What is Aperture?: Limitations."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-what-is-aperture.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-what-is-aperture-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-what-is-aperture-4.md
---

# What is Aperture?

> Source: https://tailscale.com/docs/aperture/what-is-aperture.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use What is Aperture?: Limitations.

## Limitations

Consider the following limitations before deployment. Tailscale is actively developing Aperture, so this list updates frequently.

* Tailscale requirement

  The Aperture server runs in a tailnet. Clients can connect from inside the tailnet or [from outside it][docs-aperture-connect-outside-tailnet] using an Aperture CLI bridge or [ts-unplug][xt-gh-ts-plug]. Both paths provide Tailscale-based identity. Aperture does not support direct public internet access.

* Provider support

  Metrics extraction relies on parsing provider response formats. Aperture handles OpenAI, Anthropic, Gemini, and OpenAI-compatible APIs. Refer to [Supported providers and clients][docs-aperture-provider-compatibility] for API formats and setup requirements. New providers or format changes might require updates.

* Quota capacity reductions

  Aperture persists quota bucket balances. When you reduce a bucket's capacity, Aperture caps the existing balance at the new value. The excess is not recoverable. Aperture removes buckets whose quota definitions you delete from the configuration. For details, refer to [bucket lifecycle][docs-aperture-bucket-lifecycle].

* Subscription plan authentication

## Limitations (cont. 1)

  By default, Aperture authenticates with LLM providers using API keys from provider developer platforms, such as the [Anthropic Console][xt-anthropic-console], [OpenAI Platform][xt-openai-platform], or [Google AI Studio][xt-google-ai-studio]. Aperture centrally manages those keys for shared use. Consumer and business subscription plans such as [Claude Pro or Claude Max][xt-anthropic-plans], [ChatGPT Plus, Pro, or Team][xt-openai-plans], or [Gemini Advanced][xt-gemini-plans] provide OAuth tokens rather than these API keys, so they don't fit the default centralized model. To use a subscription plan, configure a provider in [passthrough mode][docs-use-passthrough-mode]. Aperture preserves a client-supplied Authorization or x-api-key header. If the client sends neither header, Aperture uses the configured provider key.

## FAQ

What happens if a user tries to connect from outside the tailnet?

Users outside the tailnet can [connect through an Aperture CLI bridge or ts-unplug][docs-aperture-connect-outside-tailnet]. Both create a lightweight tailnet node and proxy local traffic to Aperture. Without one of them, the connection fails at the network level because Aperture listens on Tailscale interfaces.

What happens when I add a new LLM provider to the configuration?

Clients can use a new provider's models if their API formats match and the user has permission to access the model. Changing the model name does not make incompatible APIs work together. Refer to [Supported providers and clients][docs-aperture-provider-compatibility] for requirements.

What happens if a streaming response is interrupted mid-stream?

The proxy captures whatever data arrived before the interruption. Metrics extraction might fail or report partial data, but the proxy stores the partial capture for debugging.

Do clients need API keys to use Aperture?

For a shared-key provider, no. Aperture identifies users through Tailscale and adds the configured provider key. Some clients still require a placeholder API key. With [passthrough mode][docs-use-passthrough-mode], clients can send their own provider credentials. They must do so if the provider has no fallback key.

Can I use my Claude Max, ChatGPT Plus, or other subscription plan with Aperture?

Yes, through passthrough mode. Subscription plans provide OAuth tokens rather than developer-platform API keys, so they don't fit Aperture's default model of centrally managed keys. Configure the provider with auth_mode: "passthrough", and Aperture preserves a client-supplied Authorization or x-api-key header. If the client sends neither header, Aperture uses the configured provider key. Refer to [Subscription plan authentication][ar-limitations] for the trade-offs, and [Set up passthrough mode][docs-use-passthrough-mode] for the steps.
