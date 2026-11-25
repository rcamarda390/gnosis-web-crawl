---
title: "Route AI code reviews through Aperture: Troubleshoot common issues"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/route-ai-code-reviews-through-aperture.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Route AI code reviews through Aperture: Troubleshoot common issues."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-route-ai-code-reviews-through-aperture.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-route-ai-code-reviews-through-aperture-3.md
---

# Route AI code reviews through Aperture

> Source: https://tailscale.com/docs/solutions/route-ai-code-reviews-through-aperture.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route AI code reviews through Aperture: Troubleshoot common issues.

## Troubleshoot common issues

If the workflow fails, check these common causes:

| Symptom                                  | Cause                                                                                                     | Fix                                                                                             |
| :--------------------------------------- | :-------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------- |
| Connection timeout in the Tailscale step | tag:ci does not exist in tagOwners, or the runner cannot reach the coordination server.               | Verify the tag exists in your tailnet policy file and your GitHub secrets are correct.          |
| HTTP 403 from Aperture                   | The Aperture grant is missing a role entry, or the models pattern does not match the requested model. | Verify the grant includes both { "role": "user" } and a matching { "models": "..." } entry. |
| Claude Code reports an API key error     | anthropic_api_key is empty or missing.                                                                  | Set anthropic_api_key: "-" in the with: block. The value must be non-empty.                 |
| ping: <aperture-hostname> times out    | The network grant does not allow tag:ci to reach the Aperture device on port 80.                        | Check the dst and ip fields in your network access grant.                                   |

## Export logs for long-term retention (optional)

For long-term retention, you can export Aperture session logs to S3-compatible storage. Each exported record includes the caller identity, model, token counts, cost, and full session context, which you can feed into your existing cost-allocation or analytics pipelines.

For setup instructions, refer to [export usage data to S3][docs-export-usage-data-to-s3]. If you require that Aperture never store prompt or response content on disk, combine this with [zero-retention mode][docs-aperture-zero-retention] to keep S3 as the only archive.

## Next steps

With AI code reviews flowing through Aperture, consider:

* [Set per-user spending limits][docs-set-per-user-spending-limits] to cap how much your CI pipelines spend on AI reviews per day or month.
* Restrict CI runners to specific models by narrowing the models pattern in the grant, for example anthropic/claude-sonnet-5-5 instead of anthropic/**.
* Apply the same pattern to other AI-powered CI tools by setting their base URL to http://<aperture-hostname> and connecting through the tailnet.
* [Build a custom webhook][docs-build-webhook] to receive real-time notifications when CI runners make AI requests.

[docs-aperture-zero-retention]: /docs/aperture/how-to/configure-zero-retention

[docs-aperture]: /docs/aperture

[docs-build-webhook]: /docs/aperture/how-to/build-custom-webhook

[docs-export-usage-data-to-s3]: /docs/aperture/how-to/export-usage-data-to-s3

[docs-get-started]: /docs/aperture/get-started

[docs-grants]: /docs/features/access-control/grants

[docs-how-aperture-works]: /docs/aperture/how-aperture-works

[docs-oauth-clients]: /docs/features/oauth-clients

[docs-set-per-user-spending-limits]: /docs/aperture/how-to/set-per-user-spending-limits

[docs-tags]: /docs/features/tags

[docs-tailscale-github-action]: /docs/integrations/github/github-action

[docs-use-passthrough-mode]: /docs/aperture/how-to/use-passthrough-mode

[docs-workload-identity-federation]: /docs/features/workload-identity-federation

[xt-claude-code-action]: https://github.com/anthropics/claude-code-action

[xt-gh-secrets]: https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets

[xt-gh-workflow-syntax]: https://docs.github.com/en/actions/how-tos/write-workflows
