---
title: "Targets and selectors: Restrictions"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/targets-and-selectors.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Targets and selectors: Restrictions."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-13.md
---

# Targets and selectors

> Source: https://tailscale.com/docs/reference/targets-and-selectors.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Targets and selectors: Restrictions.

## Restrictions

Some targets have specific restrictions for security purposes. Review the following restrictions to understand where and how you can use each target.

* User-authenticated devices can only SSH to other devices they own or devices authenticated with a tag.
* Devices with a tag-based identity can only SSH into other tagged devices; they cannot SSH into devices with a user-based identity.
* The [autogroup:self][ar-autogroupself] selector as a destination requires specific source types: individual users, groups, or role-based autogroups (such as autogroup:member, autogroup:admin, autogroup:owner, and so on).

[ar-autogroupdanger-all]: #autogroupdanger-all

[ar-autogroupinternet]: #autogroupinternet

[ar-autogrouprole]: #autogrouprole

[ar-autogroups]: #autogroups

[ar-autogroupself]: #autogroupself

[ar-autogroupshared]: #autogroupshared

[ar-autogrouptagged]: #autogrouptagged

[ar-custom-targets]: #custom-targets

[ar-explicit-selectors]: #explicit-selector

[ar-groups]: #groups

[ar-host-alias]: #host-alias

[ar-ip-address-range]: #ip-address-range

[ar-ip-address]: #ip-address

[ar-ipsets]: #ip-sets

[ar-restrictions]: #restrictions

[ar-service]: #service

[ar-tags]: #tags

[ar-types]: #types

[ar-user]: #user

[docs-access-control]: /docs/features/access-control

[docs-acl-autoapprovers]: /docs/reference/syntax/policy-file#auto-approvers

[docs-acl-groups]: /docs/reference/syntax/policy-file#groups

[docs-acl-hosts]: /docs/reference/syntax/policy-file#hosts

[docs-acl-nodeattrs]: /docs/reference/syntax/policy-file#nodeattrs

[docs-acl-ssh]: /docs/reference/syntax/policy-file#ssh

[docs-acl-tag-owners]: /docs/reference/syntax/policy-file#tag-owners

[docs-autogroups]: /docs/reference/syntax/policy-file#autogroups

[docs-exit-nodes-grant-access]: /docs/features/exit-nodes/configure#grant-access-to-use-the-exit-node

[docs-grants]: /docs/features/access-control/grants

[docs-ipsets]: /docs/features/tailnet-policy-file/ip-sets

## Restrictions (cont. 1)

[docs-policy-syntax-acls]: /docs/reference/syntax/policy-file#acls

[docs-sharing]: /docs/features/sharing

[docs-sso-entra-sync]: /docs/integrations/identity/entra/entra-id-scim

[docs-sso-google-sync]: /docs/integrations/google-sync

[docs-sso-okta-sync]: /docs/integrations/identity/okta/okta-scim

[docs-subnets]: /docs/features/subnet-routers

[docs-tags]: /docs/features/tags

[docs-tailnet-policy-file]: /docs/features/tailnet-policy-file

[docs-tailscale-services]: /docs/features/tailscale-services

[docs-user-group-provisioning]: /docs/features/user-group-provisioning

[xt-rfc-3849]: https://www.rfc-editor.org/rfc/rfc3849.html

[xt-rfc-5737]: https://www.rfc-editor.org/rfc/rfc5737.html
