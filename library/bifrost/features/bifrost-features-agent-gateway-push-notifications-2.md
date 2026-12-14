---
title: "Push notifications: Manage saved configurations"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/push-notifications.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Push notifications: Manage saved configurations."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-push-notifications.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-push-notifications-3.md
---

# Push notifications

> Source: https://docs.getbifrost.ai/features/agent-gateway/push-notifications.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Push notifications: Manage saved configurations.

## Manage saved configurations

Open Agent Gateway → Push Configurations to find registrations by agent, task ID, config ID, or callback URL. The table also shows the tenant and last update time. Click an agent, identifier, or callback URL to filter by it. Right-click the same value to copy it.

Configurations are not automatically removed when a task finishes. Your application should call the A2A delete-task-push-configuration operation through Bifrost when it no longer needs updates. This removes the registration from both the agent server and Bifrost.

A saved trip-updates callback in Push Configurations, with agent and identifier filters

| Action | What it removes |
| - | - |
| A2A delete-task-push-configuration operation through Bifrost | Removes the upstream registration first, then the local configuration. If the upstream operation fails, Bifrost keeps the local configuration. |
| Delete in the dashboard, last resort | Removes only Bifrost's stored configuration. Bifrost stops accepting and delivering notifications for it. The registration on the agent server remains. |

> [!WARNING]
>
> Use dashboard deletion only as a last resort to clean up abandoned registrations, for example when an application failed to call the A2A delete operation. It does not clean up the agent server's copy. You still need to remove that registration through the agent's A2A API or its own management tools.

If you delete a configuration by mistake, call the A2A create-task-push-configuration operation through Bifrost again with the task ID, callback URL, and callback authentication. This registers both sides again. The dashboard cannot manually recreate a registration.

## Check delivery and errors

In Agent Logs, distinguish Push notification from Push delivery. The first records the agent's update arriving at Bifrost. The second records an attempt to send it to your application's callback. Follow the task ID, push config ID, and delivery ID to connect them.

A 202 Accepted response to the upstream agent means Bifrost queued the notification. It does not mean your application has received it.

> [accordion] Retries and duplicate updates
>
> Bifrost treats any callback HTTP 2xx response as success. Timeouts and other HTTP statuses cause retries, up to six delivery attempts. Each attempt has a 30-second timeout. Redirects are not followed.
>
> Delivery is at least once. Your callback may receive the same event again if it processed a request but Bifrost did not receive its successful response. Make callback processing idempotent. After the retry limit, the delivery stops and records the failure. A delivery whose configuration has been deleted stops without further retries.

> [accordion] An update never reaches my callback
>
> 1. Confirm the upstream agent can reach Bifrost's External Client URL and callback route.
> 2. Find the task's Push notification event. A missing event points to the agent-to-Bifrost hop. Invalid notification tokens, malformed events, and events for another task are rejected.
> 3. Find its Push delivery attempts. Check for callback authentication errors, timeouts, or non-2xx responses.
> 4. Confirm the registration still appears in Push Configurations and its callback URL is correct.
