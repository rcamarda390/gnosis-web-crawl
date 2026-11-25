---
title: "Webhooks: Events (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/webhooks.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Webhooks: Events (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-webhooks.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-webhooks-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-webhooks-4.md
---

# Webhooks

> Source: https://tailscale.com/docs/features/webhooks.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhooks: Events (cont. 1).

## Events (cont. 1)

| Category                | Event                                 | Description                                                                                                                                                                                  |
| ----------------------- | ------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tailnet management      | nodeDeleted                         | Node was deleted. This includes automatic deletion of [ephemeral nodes][docs-ephemeral-nodes].                                                                                               |
| Tailnet management      | nodeKeyExpired                      | Node key recently expired.                                                                                                                                                                   |
| Tailnet management      | nodeKeyExpiringInOneDay             | [Node key][bl-tailscale-key-management-node-keys] is going to expire in less than one day.                                                                                                   |
| Tailnet management      | nodeNeedsApproval                   | Node needs [approval][docs-device-approval]. Note that any [pre-approved nodes][docs-device-approval-pre-approve] will not generate the nodeApproved event.                                |
| Tailnet management      | nodeNeedsAuthorization (deprecated) | Node needs authorization. This event is deprecated and is replaced by nodeNeedsApproval. Your endpoint will continue to receive this event until you turn it off.                          |

## Events (cont. 2)

| Category                | Event                                 | Description                                                                                                                                                                                  |
| ----------------------- | ------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tailnet management      | nodeNeedsSignature                  | Node needs a signature from a trusted node. This event is only sent for nodes that belong to tailnets that enabled [Tailnet Lock][docs-tailnet-lock], and will not be sent for shared nodes. |
| Tailnet management      | nodeSigned                          | Node was signed by a trusted node. This applies to tailnets that enabled Tailnet Lock.                                                                                                       |
| Tailnet management      | policyUpdate                        | [Tailnet policy file][docs-tailnet-policy-file] updated.                                                                                                                                     |
| Tailnet management      | userApproved                        | User was approved.                                                                                                                                                                           |
| Tailnet management      | userCreated                         | User was created.                                                                                                                                                                            |
