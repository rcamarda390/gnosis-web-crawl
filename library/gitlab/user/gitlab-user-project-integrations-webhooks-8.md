---
title: "Webhooks: Delivery headers (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhooks
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Webhooks: Delivery headers (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhooks.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhooks-7.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhooks-9.md
---

# Webhooks

> Source: https://docs.gitlab.com/user/project/integrations/webhooks · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Webhooks: Delivery headers (cont. 1).

## Delivery headers (cont. 1)

| Header                   | Description                                                                                                                                                     | Example |
|:-------------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------|:--------|
| Idempotency-Key        | Unique ID consistent across webhook retries. Available for legacy reasons. Prefer webhook-id.                                                                 | "f5e5f430-f57b-4e6e-9fac-d9128cd7232f" |
| User-Agent             | User agent in the format "Gitlab/<VERSION>".                                                                                                                  | "GitLab/15.5.0-pre" |
| webhook-id             | Unique message ID consistent across webhook retries. Equal to Idempotency-Key.                                                                                | "f5e5f430-f57b-4e6e-9fac-d9128cd7232f" |
| webhook-signature      | Space-separated list of HMAC-SHA256 signatures, each in the format v1,{base64_signature}. Included only when a signing token is configured. | "v1,abc123def456==" |
| webhook-timestamp      | Unix timestamp (seconds since epoch) when the request was generated.                                                                                            | "1744578123" |
| X-Gitlab-Event-UUID    | Unique ID for non-recursive webhooks. Recursive webhooks (triggered by earlier webhooks) share the same value.                                                  | "13792a34-cac6-4fda-95a8-c58e00a3954e" |
| X-Gitlab-Event         | Webhook type name. Corresponds to event types in the format "<EVENT> Hook".                                                                                   | "Push Hook" |

## Delivery headers (cont. 2)

| Header                   | Description                                                                                                                                                     | Example |
|:-------------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------|:--------|
| X-Gitlab-Instance      | Hostname of the GitLab instance that sent the webhook.                                                                                                          | "https://gitlab.com" |
| X-Gitlab-Token         | Secret token for the webhook, sent as plain text. Included only when a secret token is configured.                                                              | "my-secret-token" |
| X-Gitlab-Webhook-UUID  | Unique ID for each webhook.                                                                                                                                     | "02affd2d-2cba-4033-917d-ec22d5dc4b38" |

## Image URL display in webhook body

GitLab rewrites relative image references to absolute URLs in webhook bodies.

#### Image URL rewriting example

If the original image reference in a merge request, comment, or wiki page is:

```markdown
![A Markdown image with a relative URL.](/uploads/$sha/image.png)
```

The rewritten image reference in the webhook body would be:

```markdown
![A Markdown image with an absolute URL.](https://gitlab.example.com/-/project/:id/uploads/<SHA>/image.png)
```

This example assumes:

- GitLab is installed at gitlab.example.com.
- The project ID is at 123.

#### Exceptions to image URL rewriting

GitLab does not rewrite image URLs when:

- They already use HTTP, HTTPS, or protocol-relative URLs.
- They use advanced Markdown features, such as link labels.
