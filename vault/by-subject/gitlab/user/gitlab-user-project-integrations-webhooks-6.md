---
title: "Webhooks: View webhook request history"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhooks
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Webhooks: View webhook request history."
relates_to: ["gitlab-user-project-integrations-webhooks", "gitlab-user-project-integrations-webhooks-5", "gitlab-user-project-integrations-webhooks-7"]
---

# Webhooks

> Source: https://docs.gitlab.com/user/project/integrations/webhooks · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Webhooks: View webhook request history.

## View webhook request history

View the history of webhook requests to monitor their performance and troubleshoot issues.

Prerequisites:

- For project webhooks, you must have the Maintainer or Owner role for the project.
- For group webhooks, you must have the Owner role for the group.

To view the request history for a webhook:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Settings** > **Webhooks**.
1. Select **Edit** for the webhook.
1. Go to the **Recent events** section.

The **Recent events** section displays all requests made to a webhook in the last two days.
The table includes:

- HTTP status code:
  - Green for `200`-`299` codes
  - Red for other codes
  - `internal error` for failed deliveries
- Triggered event
- Elapsed time of the request
- Relative time the request was made

![Webhook event log showing status codes and response times](img/webhook_logs_v14_4.png)

#### Inspect request and response details

Prerequisites:

- For project webhooks, you must have the Maintainer or Owner role for the project.
- For group webhooks, you must have the Owner role for the group.

Each webhook request in **Recent events** has a **Request details** page.
This page contains the body and headers of:

- The response GitLab received from the webhook receiver endpoint
- The webhook request GitLab sent

To inspect the request and response details of a webhook event:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Settings** > **Webhooks**.
1. Select **Edit** for the webhook.
1. Go to the **Recent events** section.
1. Select **View details** for the event.

To send the request again with the same data and the same `Idempotency-Key` header, select **Resend Request**.
If the webhook URL has changed, you cannot resend the request.
You can also resend the request programmatically through the project webhooks API.

## Test a webhook

Test a webhook to ensure it's working properly or to re-enable a disabled webhook.

Prerequisites:

- For project webhooks, you must have the Maintainer or Owner role for the project.
- For group webhooks, you must have the Owner role for the group.
- To test `push events`, your project must have at least one commit.

To test a webhook:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Settings** > **Webhooks** to see all webhooks for this project.
1. To test a webhook directly from the list of configured webhooks:
   1. Locate the webhook you want to test.
   1. From the **Test** dropdown list, select the type of event to test.
1. To test a webhook while editing it:
   1. Locate the webhook you want to test, and select **Edit**.
   1. Make your changes to the webhook.
   1. Select the **Test** dropdown list, then select the type of event to test.

Testing is not supported for some types of events for project and group webhooks.
For more information, see [issue 379201](https://gitlab.com/gitlab-org/gitlab/-/issues/379201).

## Webhook reference

Use this technical reference to:

- Understand how GitLab webhooks work.
- Integrate webhooks with your systems.
- Set up, troubleshoot, and optimize your webhook configurations.
