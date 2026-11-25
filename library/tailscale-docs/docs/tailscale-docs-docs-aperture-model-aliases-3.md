---
title: "Model aliases: Supported requests and model discovery"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/model-aliases.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Model aliases: Supported requests and model discovery."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases-4.md
---

# Model aliases

> Source: https://tailscale.com/docs/aperture/model-aliases.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Model aliases: Supported requests and model discovery.

## Supported requests and model discovery

Model aliases work with requests that send a JSON model field to these endpoints:

* /v1/chat/completions
* /v1/messages
* /v1/responses

Model aliases do not convert API formats. The selected destination must support the request format your client sends. For supported endpoints by provider, refer to the [provider compatibility reference][docs-provider-compatibility].

Model aliases do not work with native APIs for Google Gemini, Gemini Enterprise Agent Platform, or Amazon Bedrock InvokeModel and Converse. Bedrock Mantle endpoints supporting standard Anthropic Messages work with model aliases. Legacy /completions and /responses/compact are not supported.

Aliases do not add entries to /v1/models responses or the Aperture chat picker. Use a client that lets you enter an explicit model name rather than relying on automatic discovery. To customize model labels and ordering in the web chat interface, use [chat_models][docs-chat-models].

## Prerequisites

Before configuring model aliases, make sure you have:

* An [Aperture gateway][docs-get-started] with [admin access][docs-admin-access] to edit its configuration.
* The provider or providers named in your chosen recipe, configured with credentials for the exact models. Refer to the [Anthropic][docs-use-anthropic] and [Vercel][docs-use-vercel] setup guides for provider credentials, and the [OpenAI][docs-use-openai] guide if you use the version-upgrade or task-focused recipes. Each provider used in the provider-switching recipe needs anthropic_messages: true, enabled status, valid credentials, and the exact model ID listed in its models array.
* A device connected to your [tailnet][docs-tailnet] with curl installed, associated with a test user login.

> Note:
>
> The JSON examples in this guide are fragments to merge, not full replacement configurations. When integrating these examples into a configuration, take care to preserve administrator grants, existing aliases, providers, credentials, quotas, hooks, and unrelated settings. Additionally, you should add capabilities to an existing grant or append the example grant without duplicating a top-level key. Replace alice@example.com with your test user's login and example provider keys with your configured keys. [Grants are additive][docs-how-grants-work], including grants in your tailnet policy file. Choose alias names carefully: defining an alias that matches a concrete model redirects requests for that model to the alias destination. Avoid unintended name collisions that could intercept traffic intended for other models.

Run requests from the test user's tailnet-connected device, replacing <aperture-hostname> with your Aperture gateway's address. After configuring claude-opus-5-5 in the provider-switching recipe, send the following request:

## Prerequisites (cont. 1)

```shell
curl --fail-with-body http://<aperture-hostname>/v1/messages \
  -H "Content-Type: application/json" \
  -H "anthropic-version: 2023-06-01" \
  -d '{"model":"claude-opus-5-5","max_tokens":1024,"messages":[{"role":"user","content":"Reply with hello."}]}'
```

For the other recipes, use the alias names and prompts shown in their request examples.

Because the test device connects over Tailscale, requests authenticate with the device's Tailscale identity. You do not need to pass a provider API key in the request.

To verify requests, check the HTTP response body and open Administration > [Logs][docs-dashboard-logs] in the Aperture dashboard. The logs record the resolved provider and model. Log detail depends on your gateway capture and retention settings. The response body's model field can reflect the upstream provider's canonical model ID rather than the alias name. Model aliases route requests, but they do not guarantee identical response metadata or preserve chat sessions across different models.

## Use cases

The first recipe configures three destinations and switches providers without changing the client request. The other recipes are independent and cover version upgrades and task-focused names.
