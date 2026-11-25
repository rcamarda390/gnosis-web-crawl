---
title: "Model aliases: Request failures (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/model-aliases.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Model aliases: Request failures (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases-9.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases-11.md
---

# Model aliases

> Source: https://tailscale.com/docs/aperture/model-aliases.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Model aliases: Request failures (cont. 1).

## Request failures (cont. 1)

| Symptom                            | Diagnostic check                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| HTTP 404 Not Found                 | Check that the alias name in the request matches the configuration key exactly. If the alias resolved, check whether the user has a grant for the resolved destination model, or whether the destination supports the requested API format. Aperture returns messages such as no providers match model, no route found for model, does not have permission to use model, or model "..." is available via ..., not .... When an alias matches, the error message names the resolved destination rather than the alias. |

## Request failures (cont. 2)

| Symptom                            | Diagnostic check                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| HTTP 429 Too Many Requests         | Check the response and Logs for an assigned quota rejection or an upstream rate limit. Aperture quota errors use insufficient_quota for OpenAI requests and rate_limit_error for Anthropic requests. For diagnosis, refer to [troubleshooting Aperture][docs-troubleshooting].                                                                                                                                                                                                                                        |
