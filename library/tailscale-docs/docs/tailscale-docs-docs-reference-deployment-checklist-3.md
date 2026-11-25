---
title: "Deployment checklist: Monitor tailnet changes"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/deployment-checklist.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Deployment checklist: Monitor tailnet changes."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-deployment-checklist.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-deployment-checklist-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-deployment-checklist-4.md
---

# Deployment checklist

> Source: https://tailscale.com/docs/reference/deployment-checklist.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Deployment checklist: Monitor tailnet changes.

## Monitor tailnet changes

* Configure [webhooks][docs-webhooks] to receive important notifications to your central monitoring and alerting system—for example, your monitoring service or Slack. In particular, we recommend notifications for the following [event types][docs-webhooks-events]:
  * Device misconfiguration: exitNodeIPForwardingNotEnabled
  * Device misconfiguration: subnetIPForwardingNotEnabled
  * Tailnet management: nodeNeedsApproval
  * Tailnet management: userNeedsApproval
  * Tailnet management: userRoleUpdated
  * Webhook management: webhookUpdated
  * Webhook management: webhookDeleted

## Log streaming

* Configure [log streaming][docs-log-streaming] to stream configuration and network flow logs to your [Security Information and Event Management (SIEM)][ln-siem] system.
* Configure data retention of logs in your SIEM per your company's security policies.
* Configure alerts in your SIEM to notify you of noteworthy events. In particular, we recommend alerts for events related to settings changed through the Tailscale admin console:

  ```json
  // Other fields omitted for brevity
  {
    "action": "CREATE",
    "origin": "ADMIN_CONSOLE",
    // ...
  },
  {
    "action": "UPDATE",
    "origin": "ADMIN_CONSOLE",
    // ...
  },
  {
    "action": "DELETE",
    "origin": "ADMIN_CONSOLE",
    // ...
  },
  ```

  \[Missing snippet: visual\_policy\_editor.mdx]

[ar-end-user-client-configuration]: #end-user-client-configuration

[bl-blog-newsletter]: /blog#blog-newsletter

[co-changelog]: /changelog

[co-contact-support]: /contact/support

[co-security-bulletins]: /security-bulletins

[docs-access-control]: /docs/features/access-control

[docs-bug-report]: /docs/account/bug-report

[docs-client-metrics]: /docs/reference/tailscale-client-metrics

[docs-connection-types]: /docs/reference/connection-types

[docs-device-identity]: /docs/features/access-control/device-management/how-to/manage-identity

[docs-device-posture-conditions]: /docs/features/device-posture/postures-in-access-rules

[docs-device-posture-default-source-posture]: /docs/features/device-posture/postures-in-access-rules#default-postures-and-access-rules

[docs-device-posture-edr-and-mdm-integrations]: /docs/features/device-posture/integrations

[docs-firewall-ports]: /docs/reference/faq/firewall-ports

[docs-gitops-acls]: /docs/gitops

[docs-infrastructure-as-code]: /docs/integration-infrastructure-as-code

[docs-key-expiry-custom-auth-period]: /docs/features/access-control/key-expiry#setting-a-custom-authentication-period

[docs-log-streaming]: /docs/features/logging/log-streaming
