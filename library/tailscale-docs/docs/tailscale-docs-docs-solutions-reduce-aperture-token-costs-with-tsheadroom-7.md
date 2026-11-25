---
title: "Reduce AI token spend without changing your applications: Security notes"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/reduce-aperture-token-costs-with-tsheadroom.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Reduce AI token spend without changing your applications: Security notes."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-reduce-aperture-token-costs-with-tsheadroom.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-reduce-aperture-token-costs-with-tsheadroom-6.md
---

# Reduce AI token spend without changing your applications

> Source: https://tailscale.com/docs/solutions/reduce-aperture-token-costs-with-tsheadroom.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Reduce AI token spend without changing your applications: Security notes.

## Security notes

Understand these security properties before you run tsheadroom in production.

* tsheadroom has no public endpoint. It joins the tailnet with [tsnet][docs-tsnet], which embeds Tailscale directly into the program, so it appears as its own device with a stable [MagicDNS][docs-magicdns] name like tsheadroom.<tailnet-name>.ts.net. It is reachable only over your tailnet, where your grants gate access, so it needs no API key or bearer token of its own.

* The /config endpoint is read and write to any device that can reach tsheadroom over the tailnet. There is no per-endpoint auth, so anyone who can reach the device can read and change its compression settings, and /metrics reveals model and provider names. Give the device a tag and scope grants tightly by restricting src.

* The auth key (<ts-auth-key>) and the state directory are secrets. The state directory holds the device's private key (tailscaled.state), so keep it on durable storage and treat it as sensitive. Keep the auth key out of version control, and prefer a short expiry, because tsheadroom needs the key only for its first start.

* The fail_open policy is deliberate, so tsheadroom can never block a request even when it is down. That choice favors availability over enforcement, which is correct for a compression hook. Do not treat the hook as a security control.

* Request bodies pass through tsheadroom in memory for compression. Under the ml variant, the only outbound network call is the one-time model download from Hugging Face. A Hugging Face token authenticates that download but sends no request content. tsheadroom does not send request content to any third-party service.

## Next steps

With bulky requests compressing in production, you can tune the setup to your traffic.

* Widen models from "anthropic/" to "", or to additional providers, after you have verified response quality on the scoped grant.

* Raise POOL_SIZE in .env after the model has downloaded, so tsheadroom handles more concurrent requests. Each ml worker holds its own copy of the model, so size the pool to the host's memory.

* Adjust what tsheadroom compresses. Read the compression settings on the device with curl http://tsheadroom.<tailnet-name>.ts.net/config, and change them with a PUT to the same endpoint.

## Further exploration

These documentation topics cover the Aperture and Tailscale features this guide relies on.

* [Aperture configuration reference][docs-aperture-configuration] covers the hooks map, send_hooks, events, and the guardrail response format.

* [Build a custom webhook][docs-build-custom-webhook] describes the pre_request hook pattern that tsheadroom implements.

* [Guardrails][docs-guardrails] explains the guardrail model that tsheadroom plugs into, including the fail_policy behavior.

* [Control AI access][docs-control-access] and [Set up LLM providers][docs-set-up-providers] cover the Aperture prerequisites.

* [Auth keys][docs-auth-keys] covers the key you generated at the start.

* [Grants syntax][docs-grants-syntax] explains the grant and the policy-file dst requirement.

[ar-confirm-device]: #step-3-confirm-the-device-joined-your-tailnet

[ar-define-hook]: #step-4-define-the-hook-in-aperture

[ar-rollback]: #roll-back-or-disable-compression

[ar-security-notes]: #security-notes

[ar-troubleshooting]: #troubleshooting

[docs-aperture-configuration]: /docs/aperture/configuration

[docs-aperture-dashboard-admin]: /docs/aperture/reference/dashboard-admin

[docs-aperture]: /docs/aperture

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-build-custom-webhook]: /docs/aperture/how-to/build-custom-webhook

[docs-control-access]: /docs/aperture/control-access

[docs-grants-syntax]: /docs/reference/syntax/grants

[docs-guardrails]: /docs/aperture/guardrails

[docs-magicdns]: /docs/features/magicdns

[docs-set-up-providers]: /docs/aperture/set-up-providers

[docs-tsnet]: /docs/features/tsnet

[xt-headroom]: https://pypi.org/project/headroom-ai/

[xt-hf-tokens]: https://huggingface.co/settings/tokens
