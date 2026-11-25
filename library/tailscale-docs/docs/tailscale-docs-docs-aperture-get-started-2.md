---
title: "Get started with Aperture: Step 3: Send a test request"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/get-started.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Get started with Aperture: Step 3: Send a test request."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-get-started.md
---

# Get started with Aperture

> Source: https://tailscale.com/docs/aperture/get-started.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Get started with Aperture: Step 3: Send a test request.

## Step 3: Send a test request

The examples below use a shared provider key configured in the gateway. The Anthropic example matches step 2. To use an OpenAI example, configure a provider that supports its API format and model.

For a passthrough provider without a fallback key, you must also send provider credentials. Follow the [passthrough setup instructions][docs-use-passthrough-mode] for the required Authorization or x-api-key header.

Anthropic API format:

```shell
curl -s http://<aperture-hostname>/v1/messages \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-5-5",
    "max_tokens": 25,
    "messages": [{"role": "user", "content": "respond with: hello"}]
  }'
```

OpenAI Chat Completions API format:

```shell
curl -s http://<aperture-hostname>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-5.5",
    "messages": [{"role": "user", "content": "respond with: hello"}]
  }'
```

OpenAI Responses API format:

```shell
curl -s http://<aperture-hostname>/v1/responses \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-5.5",
    "input": [{"role": "user", "content": "respond with: hello"}]
  }'
```

If the request succeeds, Aperture is routing to your provider. Open Sessions at http://<aperture-hostname>/sessions to find the request in your personal history. Aperture admins can also inspect it on the [Logs page of the admin dashboard][docs-admin-logs].

> Note:
>
> If your device is not in the tailnet, [connect through an Aperture CLI bridge or ts-unplug][docs-connect-outside-tailnet] and replace http://<aperture-hostname> with http://localhost:<port-number> in the examples above.

## Next steps

After the test request succeeds:

* [Grant users access to models][docs-grant-model-access] so team members can send requests through Aperture.
* [Set up LLM clients][docs-use-your-tools] to route traffic from tools such as Claude Code or Codex through Aperture.
* [Use Aperture Chat][docs-chat] to let users talk to models directly from their browser.
* [Set spending limits][docs-manage-spending] to control costs across your organization.
* [Connect devices outside your tailnet][docs-connect-outside-tailnet] if team members need access from devices that aren't in the tailnet.
* [Proxy MCP servers and HTTP APIs][docs-aperture-connectors] to give AI agents authenticated access to external tools through Aperture.

[co-contact-sales]: /contact/sales

[docs-aperture-configuration]: /docs/aperture/configuration

[docs-aperture-connectors]: /docs/aperture/connectors

[docs-aperture-default-configuration]: /docs/aperture/configuration#default-configuration

[docs-connect-outside-tailnet]: /docs/aperture/connect-outside-tailnet

[docs-grant-model-access]: /docs/aperture/how-to/grant-model-access

[docs-manage-spending]: /docs/aperture/manage-spending

[docs-provider-compatibility]: /docs/aperture/reference/supported-providers-clients

[docs-set-up-chat-ui]: /docs/aperture/how-to/set-up-chat-ui

[docs-set-up-providers]: /docs/aperture/set-up-providers

[docs-tailnet]: /docs/concepts/tailnet

[docs-use-passthrough-mode]: /docs/aperture/how-to/use-passthrough-mode

[docs-use-your-tools]: /docs/aperture/use-your-tools

[docs-use-openai-compatible-provider]: /docs/aperture/how-to/use-openai-compatible-provider

[docs-admin-logs]: /docs/aperture/reference/dashboard-admin#logs

[docs-chat]: /docs/aperture/reference/chat

[docs-what-is-aperture]: /docs/aperture/what-is-aperture

[xt-anthropic-console]: https://console.anthropic.com

[xt-aperture-signup]: https://aperture.tailscale.com

[xt-google-ai-studio]: https://aistudio.google.com

## Next steps (cont. 1)

[xt-openai-platform]: https://platform.openai.com

[docs-use-openai]: /docs/aperture/how-to/use-openai
