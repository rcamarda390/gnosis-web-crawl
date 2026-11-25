---
title: "Get started with Aperture"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/get-started.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Get started with Aperture."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-get-started-2.md
---

# Get started with Aperture

> Source: https://tailscale.com/docs/aperture/get-started.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Get started with Aperture.

Last validated Sep 29, 2026

[Start using Aperture](https://aperture.tailscale.com/)

> Note:
>
> You can purchase tokens directly within Aperture. To use your own API keys with Aperture on a plan other than the personal Tailscale plan, [contact sales][co-contact-sales].

Sign up for Aperture, configure an LLM provider, and send a test request. To learn what Aperture does, refer to [What is Aperture?][docs-what-is-aperture].

## Prerequisites

Before you begin, confirm you have the following:

* An API key from an LLM provider's developer platform. Aperture supports OpenAI, Anthropic, Google Gemini, OpenRouter, Amazon Bedrock, the Gemini Enterprise Agent Platform, and [OpenAI-compatible providers][docs-use-openai-compatible-provider]. Refer to [Supported providers and clients][docs-provider-compatibility] for API formats and setup requirements. Get an API key from the provider's developer portal (for example, the [Anthropic Console][xt-anthropic-console], [OpenAI Platform][xt-openai-platform], or [Google AI Studio][xt-google-ai-studio]).

  > Note:
  >
  > You can also use a subscription plan through [passthrough mode][docs-use-passthrough-mode]. Plans such as Claude Pro, ChatGPT Plus, or Gemini Advanced provide OAuth tokens rather than developer API keys. Aperture forwards the client's Authorization or x-api-key header. If the client sends neither header, Aperture uses the configured provider key.

* A device connected to your tailnet. Aperture listens at http://<aperture-hostname> in your [tailnet][docs-tailnet]. Your device must be running Tailscale and connected to the same tailnet as your Aperture gateway. If you need to connect a device that is not in the tailnet, refer to [connect devices outside your tailnet][docs-connect-outside-tailnet].

## Step 1: Sign up for Aperture

1. Visit [aperture.tailscale.com][xt-aperture-signup] and complete the sign-up form. If you don't have a Tailscale account, the sign-up process creates a free one for you.
2. Open http://<aperture-hostname>/ and confirm that the Aperture web portal loads. If you are an Aperture admin, you can open the admin dashboard at http://<aperture-hostname>/admin/.

## Step 2: Configure an LLM provider

Adding a provider is an admin task. You can use either the visual Providers page or the JSON Configuration editor.

Visual editor: \[Missing snippet: aperture\_admin\_nav.mdx] Fill in the provider name, base URL, API key, and model list through the form interface.

JSON editor: \[Missing snippet: aperture\_admin\_nav.mdx] Paste or write the configuration directly. The following example configures Anthropic with two Claude models:

```json
{
  "providers": {
    "anthropic": {
      "baseurl": "https://api.anthropic.com",
      "apikey": "<anthropic-api-key>",
      "models": [
        "claude-sonnet-5-5",
        "claude-opus-5-5"
      ],
      "authorization": "x-api-key",
      "compatibility": {
        "anthropic_messages": true
      }
    }
  }
}
```

For provider-specific instructions, refer to [Set up LLM providers][docs-set-up-providers]. For all available settings, refer to the [configuration reference][docs-aperture-configuration].

> Note:
>
> The [default configuration][docs-aperture-default-configuration] includes subscription passthrough providers rather than shared API keys. To use your own API key, configure a provider as shown above.
