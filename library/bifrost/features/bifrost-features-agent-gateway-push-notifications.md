---
title: "Push notifications"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/push-notifications.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Push notifications."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-push-notifications-2.md
---

# Push notifications

> Source: https://docs.getbifrost.ai/features/agent-gateway/push-notifications.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Push notifications.

> Receive A2A task updates at your callback endpoint and manage their registrations through Bifrost.

An agent may take minutes to finish a task. With A2A push notifications, your application gives it a callback URL and receives updates there. Your application can close its original connection instead of keeping a stream open or repeatedly fetching the task.

A push configuration belongs to an A2A task. It describes where to send updates and how to authenticate to that receiver. It is separate from the credentials Bifrost uses to call your agent.

Before registering a callback, configure the public base URL and callback route in [Gateway settings and transports](by-subject/bifrost/features/bifrost-features-agent-gateway-configuration.md). The upstream agent must support A2A push notifications.

## Register your application's callback

Use your A2A client's create-task-push-configuration operation through the registered agent's Bifrost endpoint. Supply the task ID, your callback URL, and any callback authentication. You can also include a push configuration when sending a message.

Your callback must accept HTTP POST requests with Content-Type: application/a2a+json. If you supply a notification token, Bifrost sends it in A2A-Notification-Token.

> [!NOTE]
>
> Callback authentication supports Basic and Bearer schemes. Both require a credential.

For example, a callback request using Bearer authentication includes:

```http theme={null}
POST /callbacks/research HTTP/1.1
Content-Type: application/a2a+json
A2A-Notification-Token: <your-notification-token>
Authorization: Bearer <your-callback-credential>
```

Use an absolute HTTP or HTTPS callback URL without credentials embedded in the URL.

> [accordion] What happens during registration?
>
> Bifrost replaces your callback URL and credentials with its own callback URL and a separate notification token before calling the upstream agent. It stores your original callback configuration so it can deliver updates to your application.
>
> An explicit create operation registers the upstream configuration first, then saves the local configuration. If local storage fails, Bifrost attempts to remove the upstream registration and returns an error.
>
> Get and list operations read Bifrost's stored configuration without calling the upstream agent. They return your original callback URL, omit the notification token, and include only the authentication scheme. Callback credentials are write-only.

## Register your application's callback (cont. 1)

> [accordion] Why is this stored in the configuration database?
>
> Bifrost stores both callback registrations and pending deliveries in the configuration database. An accepted update must survive a crash, and each delivery attempt needs to update its retry count, next attempt time, and status reliably. The configuration database provides durable storage, immediate reads, and transactional updates for this work.
>
> An in-memory KV store loses pending deliveries on restart. Log stores such as ClickHouse are built for recording and querying events, rather than repeatedly updating a delivery queue. Agent Logs still record notification and delivery attempts, while the configuration database tracks what remains to be delivered.
