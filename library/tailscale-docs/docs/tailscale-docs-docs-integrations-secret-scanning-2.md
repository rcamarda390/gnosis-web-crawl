---
title: "Scanning for exposed Tailscale secrets: TruffleHog"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/secret-scanning.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Scanning for exposed Tailscale secrets: TruffleHog."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-secret-scanning.md
---

# Scanning for exposed Tailscale secrets

> Source: https://tailscale.com/docs/integrations/secret-scanning.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Scanning for exposed Tailscale secrets: TruffleHog.

## TruffleHog

[TruffleHog][xt-trufflesecurity-trufflehog] scans across your platforms to look for leaked secrets. If it detects a possible Tailscale secret, TruffleHog makes an API call to a Tailscale endpoint to determine whether the secret is an actual active secret. If the secret is active, TruffleHog contacts the user whose data source contains the secret.

The TruffleHog API call to the Tailscale endpoint does not modify your tailnet, it merely checks if a secret is an active Tailscale key.

When Tailscale receives notice of an exposed secret from TruffleHog, Tailscale does not automatically revoke the secret.

[docs-api-authentication]: /docs/reference/tailscale-api#authentication

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-key-prefixes]: /docs/reference/key-prefixes

[docs-key-secret-management]: /docs/reference/key-secret-management

[docs-oauth-clients]: /docs/features/oauth-clients

[docs-webhooks-webhook-secret]: /docs/features/webhooks#webhook-secret

[ln-what-is-scim]: /learn/what-is-scim

[xt-gitguardian]: https://www.gitguardian.com

[xt-gitlab-artifact-report]: https://docs.gitlab.com/ee/ci/yaml/artifacts_reports.html

[xt-gitlab-secret-detection-enable]: https://docs.gitlab.com/user/application_security/secret_detection/secret_push_protection/#enable-secret-push-protection-in-a-project

[xt-gitlab-secret-detection]: https://docs.gitlab.com/user/application_security/secret_detection/

[xt-gitlab]: https://about.gitlab.com

[xt-trufflesecurity-trufflehog]: https://trufflesecurity.com/trufflehog

[xt-github-secret-scanning]: https://docs.github.com/en/code-security/secret-scanning/about-secret-scanning

[xt-github]: https://github.com

[docs-security-contact]: /docs/reference/contact-preferences#setting-the-security-issues-email
