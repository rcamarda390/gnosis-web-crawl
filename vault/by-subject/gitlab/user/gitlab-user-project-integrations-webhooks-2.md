---
title: "Webhooks: Create a webhook (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhooks
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Webhooks: Create a webhook (cont. 1)."
relates_to: ["gitlab-user-project-integrations-webhooks", "gitlab-user-project-integrations-webhooks-3"]
---

# Webhooks

> Source: https://docs.gitlab.com/user/project/integrations/webhooks · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Webhooks: Create a webhook (cont. 1).

## Create a webhook (cont. 1)

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Settings** > **Webhooks**.
1. Select **Add new webhook**.
1. In **URL**, enter the URL of the webhook endpoint.
   Use percent-encoding for special characters.
1. Optional. Enter a **Name** and **Description** for the webhook.
1. Optional. Configure request authentication. Use a signing token for stronger security:
   - **Signing token** (recommended): Select **Generate signing token**.
     Copy and save the token now because it is displayed only once.
     Your webhook endpoint can use this token to [verify the HMAC-SHA256 signature](#verify-the-signature).
   - **Secret token** (not recommended): Enter a token in the **Secret token** field.
     This token is sent as plain text in the `X-Gitlab-Token` HTTP header and provides weaker
     security guarantees than a signing token. Use the signing token instead for new webhooks.
1. In the **Trigger** section, select the events to trigger the webhook.
1. Optional. To send GitLab Duo flow lifecycle events to this webhook, under
   **GitLab Duo Agent Platform**, select the **Send Duo flow events to this webhook** checkbox.
   This section appears only where
   [GitLab Duo flow webhook callbacks](../../duo_agent_platform/flows/webhook_callbacks.md) are
   available.
1. Optional. To disable SSL verification, clear the **Enable SSL verification** checkbox.
1. Select **Add webhook**.

## Signing tokens

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/19367) in GitLab 19.0 [with a feature flag](../../../administration/feature_flags/_index.md) named `webhook_signing_token`. Enabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/596374) in GitLab 19.1. Feature flag `webhook_signing_token` removed.

{{< /history >}}

Use a signing token to verify that webhook payloads originate from GitLab and have not been tampered with.
Unlike the secret token, the signing token is
used to compute an HMAC-SHA256 signature over the payload. This means recipients can independently verify
both the authenticity and integrity of the received payload.

GitLab webhook delivery follows the [Standard Webhooks](https://www.standardwebhooks.com/)
specification. Every webhook request includes the `webhook-id` and `webhook-timestamp` headers.
When a signing token is configured, GitLab also includes the `webhook-signature` header with the
HMAC-SHA256 signature. Each signature has the format `v1,{base64_signature}`. The header might
contain multiple space-separated signatures. GitLab currently sends one signature, but this
might change in the future. The signature is computed over the string
`{message_id}.{timestamp}.{body}`, where:

- `{message_id}` is the value of the `webhook-id` header.
- `{timestamp}` is the value of the `webhook-timestamp` header.
- `{body}` is the raw JSON request body.

#### Verify the signature

To verify the signature in your webhook endpoint:
