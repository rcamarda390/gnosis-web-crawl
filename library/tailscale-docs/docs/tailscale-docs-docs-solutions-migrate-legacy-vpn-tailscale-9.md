---
title: "Migrate from a legacy VPN to Tailscale: Monitor tailnet configuration and network flow"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/migrate-legacy-vpn-tailscale.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Migrate from a legacy VPN to Tailscale: Monitor tailnet configuration and network flow."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale-8.md
---

# Migrate from a legacy VPN to Tailscale

> Source: https://tailscale.com/docs/solutions/migrate-legacy-vpn-tailscale.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate from a legacy VPN to Tailscale: Monitor tailnet configuration and network flow.

## Monitor tailnet configuration and network flow

[Configuration audit logs][docs-audit-logging] let you identify *who* did *what*, and *when*, in your tailnet. Configuration audit logs record actions that modify a tailnet's configuration, including the type of action, the actor, the target resource, and the time. Tailscale enables configuration audit logs for all tailnets and you cannot turn them off. You can monitor your configuration audit logs in the [Logs](https://console.tailscale.com/admin/logs) page of the admin console.

Network flow logs let you understand how and when nodes in your tailnet connect to each other. The data captured in network logs is the flow of network traffic, not the contents of network traffic. Tailscale does not and cannot inspect your traffic. For information about enabling network flow logs, refer to [Enable network flow logs][docs-network-flow-logs-enable].

[ar-add-second-device]: #add-a-second-device-to-your-tailnet

[bl-how-nat-traversal-works]: /blog/how-nat-traversal-works

[co-download]: /download

[docs-acl-samples-default-allow-all]: /docs/reference/examples/acls#allow-all-default-acl

[docs-acl-syntax-autoapprovers]: /docs/reference/syntax/policy-file#autoapprovers

[docs-acl-syntax-autogroups]: /docs/reference/syntax/policy-file#autogroups

[docs-acl-syntax-groups]: /docs/reference/syntax/policy-file#groups

[docs-app-connectors]: /docs/features/app-connectors

[docs-audit-logging]: /docs/features/logging/audit-logging

[docs-auth-keys-register]: /docs/features/access-control/auth-keys#register-a-node-with-the-auth-key

[docs-cli-macos]: /docs/reference/tailscale-cli?tab=macos#using-the-tailscale-cli

[docs-cli]: /docs/reference/tailscale-cli

[docs-device-approval-enable]: /docs/features/access-control/device-management/device-approval#enable-device-approval-for-your-network

[docs-enabling-https]: /docs/how-to/set-up-https-certificates

[docs-exit-nodes-allow-admin-console]: /docs/features/exit-nodes/configure#allow-the-exit-node-from-the-admin-console

## Monitor tailnet configuration and network flow (cont. 1)

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-grants]: /docs/features/access-control/grants

[docs-invite-users]: /docs/features/sharing/how-to/invite-users

[docs-magicdns]: /docs/features/magicdns

[docs-manage]: /docs/manage

[docs-network-flow-logs-enable]: /docs/features/logging/network-flow-logs#enable-network-flow-logs

[docs-quick-guide-exit-nodes]: /docs/features/exit-nodes/how-to/setup

[docs-ssh-session-recording]: /docs/features/tailscale-ssh/tailscale-ssh-session-recording

[docs-sso-custom-oidc]: /docs/integrations/identity/custom-oidc

[docs-sso-okta]: /docs/integrations/identity/okta

[docs-sso-onelogin]: /docs/integrations/identity/onelogin

[docs-sso-providers]: /docs/integrations/identity

[docs-subnets-enable-admin-console]: /docs/features/subnet-routers#enable-subnet-routes-from-the-admin-console

[docs-subnets-linux-access-rules]: /docs/features/subnet-routers?tab=linux#add-access-rules-for-the-advertised-subnet-routes

[docs-subnets-setup]: /docs/features/subnet-routers#set-up-a-subnet-router

[docs-subnets]: /docs/features/subnet-routers

[docs-tags]: /docs/features/tags

[docs-tailnet-policy-file]: /docs/features/tailnet-policy-file

[docs-tailscale-ssh-check-mode]: /docs/features/tailscale-ssh#check-mode

[docs-tailscale-ssh]: /docs/features/tailscale-ssh

[docs-user-approval-enable]: /docs/features/access-control/user-approval#enable-user-approval-for-your-network

[docs-user-roles-admin]: /docs/reference/user-roles#admin

[docs-user-roles-member]: /docs/reference/user-roles#member

[docs-user-roles-permission-matrix]: /docs/reference/user-roles#permission-matrix

[docs-user-roles]: /docs/reference/user-roles
