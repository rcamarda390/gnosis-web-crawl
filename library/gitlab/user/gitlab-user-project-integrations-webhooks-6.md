---
title: "Webhooks: Test a webhook"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhooks
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Webhooks: Test a webhook."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhooks.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhooks-5.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhooks-7.md
---

# Webhooks

> Source: https://docs.gitlab.com/user/project/integrations/webhooks · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Webhooks: Test a webhook.

## Test a webhook

Test a webhook to ensure it's working properly or to re-enable a disabled webhook.

Prerequisites:

- For project webhooks, you must have the Maintainer or Owner role for the project.
- For group webhooks, you must have the Owner role for the group.
- To test push events, your project must have at least one commit.

To test a webhook:

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select Settings > Webhooks to see all webhooks for this project.
1. To test a webhook directly from the list of configured webhooks:
   1. Locate the webhook you want to test.
   1. From the Test dropdown list, select the type of event to test.
1. To test a webhook while editing it:
   1. Locate the webhook you want to test, and select Edit.
   1. Make your changes to the webhook.
   1. Select the Test dropdown list, then select the type of event to test.

Testing is not supported for some types of events for project and group webhooks.
For more information, see [issue 379201](https://gitlab.com/gitlab-org/gitlab/-/issues/379201).

## Webhook reference

Use this technical reference to:

- Understand how GitLab webhooks work.
- Integrate webhooks with your systems.
- Set up, troubleshoot, and optimize your webhook configurations.

## Webhook receiver requirements

Implement fast and stable webhook receiver endpoints to ensure reliable webhook delivery.

Slow, unstable, or incorrectly configured receivers might be disabled automatically.
Invalid HTTP responses are treated as failed requests.

To optimize your webhook receivers:

1. Respond quickly with a 200 or 201 status:
   - Avoid processing webhooks in the same request.
   - Use a queue to handle webhooks after receiving them.
   - Respond before the timeout limit to prevent automatic disabling on GitLab.com.
1. Handle potential duplicate events:
   - Prepare for duplicate events if a webhook times out.
   - Ensure your endpoint is consistently fast and stable.
1. Minimize response headers and body:
   - GitLab stores response headers and body for later inspection.
   - Limit the number and size of returned headers.
   - Consider responding with an empty body.
1. Use appropriate status codes:
   - Return client error status responses (4xx range) only for misconfigured webhooks.
   - For unsupported events, return 400 or ignore the payload.
   - Avoid 500 server error responses for handled events.
