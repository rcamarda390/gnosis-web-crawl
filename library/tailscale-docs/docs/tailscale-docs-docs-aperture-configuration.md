---
title: "Aperture configuration reference"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-2.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference.

Last validated Nov 13, 2026

> Note:
>
> You can purchase tokens directly within Aperture. To use your own API keys with Aperture on a plan other than the personal Tailscale plan, [contact sales][co-contact-sales].

[Aperture by Tailscale][docs-aperture] uses a JSON configuration for LLM providers, access control, and integrations. It controls which models are available, how requests authenticate with providers, and who can access them.

Admins can edit the complete configuration as HuJSON at /admin/settings/config, under Administration > Configuration in the [admin dashboard][docs-aperture-dashboard-admin]. HuJSON accepts comments and trailing commas, as shown in the following examples. Standard JSON is also valid. Visual editors include Providers at /admin/settings/providers and Grants at /admin/settings/grants.

This topic is part of the [Aperture reference][docs-aperture-reference] documentation.

> Note:
>
> Use the visual editors under Administration for most configuration tasks. Use this reference to review the complete configuration, automate updates, or set options that the visual editors do not expose.

## Minimal configuration

A typical setup includes at least one provider with a base URL and at least one model. If you use only MCP servers or connectors, you can omit providers. Keep or add [role and model grants][docs-aperture-grant-model-access] so that users can access the model. The following example is a provider-only fragment. Add it to your current configuration instead of using it to replace the configuration:

```json
{
  "providers": {
    "anthropic": {
      "baseurl": "https://api.anthropic.com",
      "apikey": "<anthropic-api-key>",
      "models": [
        "claude-sonnet-5-5",
        "claude-opus-5-5",
      ],
      "authorization": "x-api-key",
      "compatibility": {
        "anthropic_messages": true,
      }
    }
  }
}
```

If you omit apikey, Aperture continues to run. Most providers require an API key for authentication, so add one unless your provider handles authentication differently.

> Note:
>
> The apikey field takes an API key from the provider's developer platform, which is the standard way to authenticate a provider. Consumer and business subscription plans such as [Claude Pro or Claude Max][xt-anthropic-plans], [ChatGPT Plus, Pro, or Team][xt-openai-plans], and [Gemini Advanced][xt-gemini-plans] issue OAuth tokens rather than API keys, so there is no key to put in this field. To use a subscription plan, configure the provider with auth_mode: "passthrough" and let each client forward its own credential to the upstream. For more information, refer to [Set up passthrough mode][docs-use-passthrough-mode].
