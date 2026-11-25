---
title: "Reduce AI token spend without changing your applications: Troubleshooting (cont. 2)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/reduce-aperture-token-costs-with-tsheadroom.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Reduce AI token spend without changing your applications: Troubleshooting (cont. 2)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-reduce-aperture-token-costs-with-tsheadroom.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-reduce-aperture-token-costs-with-tsheadroom-5.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-reduce-aperture-token-costs-with-tsheadroom-7.md
---

# Reduce AI token spend without changing your applications

> Source: https://tailscale.com/docs/solutions/reduce-aperture-token-costs-with-tsheadroom.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Reduce AI token spend without changing your applications: Troubleshooting (cont. 2).

## Troubleshooting (cont. 2)

| Symptom                                           | Cause                                                                                                                                                                                                                                                                                                                             | Fix                                                                                                                                                                                                                                                                                                                                 |
| :------------------------------------------------ | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| No requests reach the device at all               | Aperture cannot resolve or call the hook, or the send_hooks name does not match.                                                                                                                                                                                                                                                | From a tailnet device, [repeat the request test][ar-confirm-device]. If it returns no JSON, the problem is the device or its URL, not Aperture. Confirm the grant's send_hooks entry names the hook exactly as you named it [when you defined the hook][ar-define-hook] (headroom).                                             |

## Troubleshooting (cont. 3)

If the first request is slow or times out, account for the one-time model load. Each ml worker loads the compression model at startup, before it reports ready (refer to Step 2). On a fresh host, it also downloads roughly 600 MB, which can take up to about 60 seconds. A request that arrives while the workers are still loading blocks until a worker is ready, then returns modify, unless the caller cancels first. If cold requests exceed the Aperture hook timeout and fail open, raise the timeout above the 30s you set when you defined the hook, or set a Hugging Face token to avoid rate-limited model downloads. Generate a read-scoped token on the [Hugging Face tokens page][xt-hf-tokens].
