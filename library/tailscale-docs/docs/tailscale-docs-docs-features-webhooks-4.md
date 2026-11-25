---
title: "Webhooks: Events (cont. 3)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/webhooks.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Webhooks: Events (cont. 3)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-webhooks.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-webhooks-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-webhooks-5.md
---

# Webhooks

> Source: https://tailscale.com/docs/features/webhooks.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhooks: Events (cont. 3).

## Events (cont. 3)

| Category                | Event                                 | Description                                                                                                                                                                                  |
| ----------------------- | ------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tailnet management      | userNeedsApproval                   | User needs [approval][docs-user-approval].                                                                                                                                                   |
| Tailnet management      | userRoleUpdated                     | User role was [changed][docs-changing-user-roles].                                                                                                                                           |
| Webhook management      | test                                | Webhook test event was generated.                                                                                                                                                            |
| Webhook management      | webhookDeleted                      | Webhook was deleted. This event is subscribed by default and cannot be disabled.                                                                                                             |
| Webhook management      | webhookUpdated                      | Webhook was updated. This event is subscribed by default and cannot be disabled.                                                                                                             |

## Events payload

Webhook events are sent as JSON objects with the following fields:

* timestamp: Time the event occurred, formatted as a RFC 3339 string.
* version: Version of the event payload.
* type: Type of the event (as listed in the table above).
* tailnet: Name of the tailnet where the event occurred.
* message: Human-readable summary of the event.
* data (Optional): Per-event payload with additional data. Most events will have an actor field that identifies the user or automated process that did the action that triggered the event. It is the same actor that is included in [configuration audit log entries][docs-audit-logging-log-structure].

Multiple events may be sent in one payload to minimize overhead. The root payload object is always an array of events.

The following shows an example events payload sent to a webhook endpoint:
