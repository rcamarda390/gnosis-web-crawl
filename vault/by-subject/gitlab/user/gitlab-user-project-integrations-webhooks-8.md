---
title: "Webhooks: Delivery headers"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhooks
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Webhooks: Delivery headers."
relates_to: ["gitlab-user-project-integrations-webhooks", "gitlab-user-project-integrations-webhooks-7", "gitlab-user-project-integrations-webhooks-9"]
---

# Webhooks

> Source: https://docs.gitlab.com/user/project/integrations/webhooks · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Webhooks: Delivery headers.

## Delivery headers

{{< history >}}

- `Idempotency-Key` header [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/388692) in GitLab 17.4.
- `webhook-id` and `webhook-timestamp` headers [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/19367) in GitLab 19.0.
- `webhook-signature` header [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/19367) in GitLab 19.0 [with a feature flag](../../../administration/feature_flags/_index.md) named `webhook_signing_token`. Enabled by default.
- Feature flag `webhook_signing_token` [removed](https://gitlab.com/gitlab-org/gitlab/-/issues/596374) in GitLab 19.1.

{{< /history >}}

GitLab includes the following headers in webhook requests to your endpoint.

## Delivery headers (cont. 1)

| Header                   | Description                                                                                                                                                     | Example |
|:-------------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------|:--------|
| `Idempotency-Key`        | Unique ID consistent across webhook retries. Available for legacy reasons. Prefer `webhook-id`.                                                                 | `"f5e5f430-f57b-4e6e-9fac-d9128cd7232f"` |
| `User-Agent`             | User agent in the format `"Gitlab/<VERSION>"`.                                                                                                                  | `"GitLab/15.5.0-pre"` |
| `webhook-id`             | Unique message ID consistent across webhook retries. Equal to `Idempotency-Key`.                                                                                | `"f5e5f430-f57b-4e6e-9fac-d9128cd7232f"` |
| `webhook-signature`      | Space-separated list of HMAC-SHA256 signatures, each in the format `v1,{base64_signature}`. Included only when a [signing token](#signing-tokens) is configured. | `"v1,abc123def456=="` |
| `webhook-timestamp`      | Unix timestamp (seconds since epoch) when the request was generated.                                                                                            | `"1744578123"` |
| `X-Gitlab-Event-UUID`    | Unique ID for non-recursive webhooks. Recursive webhooks (triggered by earlier webhooks) share the same value.                                                  | `"13792a34-cac6-4fda-95a8-c58e00a3954e"` |
| `X-Gitlab-Event`         | Webhook type name. Corresponds to event types in the format `"<EVENT> Hook"`.                                                                                   | `"Push Hook"` |

## Delivery headers (cont. 2)

| Header                   | Description                                                                                                                                                     | Example |
|:-------------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------|:--------|
| `X-Gitlab-Instance`      | Hostname of the GitLab instance that sent the webhook.                                                                                                          | `"https://gitlab.com"` |
| `X-Gitlab-Token`         | Secret token for the webhook, sent as plain text. Included only when a secret token is configured.                                                              | `"my-secret-token"` |
| `X-Gitlab-Webhook-UUID`  | Unique ID for each webhook.                                                                                                                                     | `"02affd2d-2cba-4033-917d-ec22d5dc4b38"` |
