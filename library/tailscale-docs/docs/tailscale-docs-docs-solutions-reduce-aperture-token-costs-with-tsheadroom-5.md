---
title: "Reduce AI token spend without changing your applications: Troubleshooting (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/reduce-aperture-token-costs-with-tsheadroom.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Reduce AI token spend without changing your applications: Troubleshooting (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-reduce-aperture-token-costs-with-tsheadroom.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-reduce-aperture-token-costs-with-tsheadroom-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-reduce-aperture-token-costs-with-tsheadroom-6.md
---

# Reduce AI token spend without changing your applications

> Source: https://tailscale.com/docs/solutions/reduce-aperture-token-costs-with-tsheadroom.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Reduce AI token spend without changing your applications: Troubleshooting (cont. 1).

## Troubleshooting (cont. 1)

| Symptom                                           | Cause                                                                                                                                                                                                                                                                                                                             | Fix                                                                                                                                                                                                                                                                                                                                 |
| :------------------------------------------------ | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Every request logs allow and nothing compresses | The grant does not match, or the body has nothing worth compressing. A line that reads allow(noop) means nothing was worth compressing, such as a short chat. A line that reads allow(passthrough) means the body had no messages array, such as an embeddings call or a Gemini contents body. Both are correct behavior. | Confirm the grant's src covers your users and its models covers the models you call. If prose specifically is not shrinking, confirm the build used the ml variant (HEADROOM_VARIANT=ml in .env, then docker compose up -d --build), and read live settings with curl http://tsheadroom.<tailnet-name>.ts.net/config. |
