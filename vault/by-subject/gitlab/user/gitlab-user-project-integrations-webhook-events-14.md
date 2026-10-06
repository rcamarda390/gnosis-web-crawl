---
title: "Webhook events: Complete payload example"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Webhook events: Complete payload example."
relates_to: ["gitlab-user-project-integrations-webhook-events", "gitlab-user-project-integrations-webhook-events-13", "gitlab-user-project-integrations-webhook-events-15"]
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Webhook events: Complete payload example.

## Complete payload example

Request header:

```plaintext
X-Gitlab-Event: Merge Request Hook
```

The following example is a complete merge request webhook payload for an `open` action.
Deprecated fields are omitted for clarity. For a list of deprecated fields and their
recommended alternatives, see [deprecated fields](#deprecated-fields).
