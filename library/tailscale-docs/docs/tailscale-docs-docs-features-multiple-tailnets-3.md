---
title: "Manage multiple tailnets: Limitations"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/multiple-tailnets.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Manage multiple tailnets: Limitations."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-multiple-tailnets.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-multiple-tailnets-2.md
---

# Manage multiple tailnets

> Source: https://tailscale.com/docs/features/multiple-tailnets.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage multiple tailnets: Limitations.

## Limitations

* All users in your organization will be able to join additional tailnets that are created. If you want to restrict who is able to join an additional tailnet, you must turn on [User approval][docs-user-approval] for that tailnet. At a future date, Tailscale will introduce granular access rules to determine which users are allowed to join additional tailnets.

  [docs-user-approval]: /docs/features/access-control/user-approval
* All additional tailnets must use the same domain and identity provider as your existing tailnet. At a future date, Tailscale will allow arbitrary combinations of identity providers and domains in your organization.
* Allow Everyone to [join external tailnets][docs-invite-any-user-join-external-tailnets] to let users join additional tailnets. You can still use [User and group provisioning][ar-user-and-group-provisioning] to control which groups and users can access resources within each tailnet.
* A GitHub organization account for [identity][docs-provisioning] cannot be used to enable or create multiple tailnets.

[ar-user-and-group-provisioning]: #user-and-group-provisioning

[co-contact-sales]: /contact/sales

[docs-access-control]: /docs/features/access-control

[docs-acl-tests]: /docs/reference/syntax/policy-file#tests

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-display-name]: /docs/concepts/tailnet-name#display-name

[docs-invite-any-user-join-external-tailnets]: /docs/features/sharing/how-to/invite-any-user#enable-or-disable-joining-external-tailnets

[docs-provisioning]: /docs/features/user-group-provisioning

[docs-tailnet-id]: /docs/concepts/tailnet-name#tailnet-id

[docs-tailnet-policy-file]: /docs/features/tailnet-policy-file
