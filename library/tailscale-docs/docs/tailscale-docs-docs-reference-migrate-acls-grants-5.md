---
title: "Migrate from ACLs to grants: Troubleshooting common issues"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/migrate-acls-grants.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Migrate from ACLs to grants: Troubleshooting common issues."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-migrate-acls-grants.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-migrate-acls-grants-4.md
---

# Migrate from ACLs to grants

> Source: https://tailscale.com/docs/reference/migrate-acls-grants.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate from ACLs to grants: Troubleshooting common issues.

## Troubleshooting common issues

Even with careful planning and testing, you might encounter some challenges during your migration.

If you notice missing permissions after migration, double-check that you converted all ACL entries to grants correctly. A common mistake is forgetting to include all ports or protocols in the ip field or omitting certain destinations when consolidating multiple ACL entries.

In complex setups, you might encounter overlapping grants that create unexpected access patterns. Review your grants to ensure that they don't inadvertently provide more access than intended, particularly when dealing with wildcards or ranges in the ip field.

For more troubleshooting guidance, refer to [Troubleshooting grants][docs-grants-troubleshooting].

[docs-acls]: /docs/features/access-control/acls

[docs-audit-logging]: /docs/features/logging/audit-logging

[docs-connect-to-devices]: /docs/how-to/connect-to-devices

[docs-grants-troubleshooting]: /docs/reference/troubleshooting/grants

[docs-grants-vs-acls]: /docs/reference/grants-vs-acls

[docs-grants]: /docs/features/access-control/grants

[docs-tags]: /docs/features/tags

[docs-tailnet-policy-file]: /docs/features/tailnet-policy-file

[docs-tailnet]: /docs/concepts/tailnet

[docs-tailscale-ssh]: /docs/features/tailscale-ssh

[docs-targets-autogroups]: /docs/reference/targets-and-selectors#autogroups

[docs-targets]: /docs/reference/targets-and-selectors

[docs-via]: /docs/features/access-control/grants/grants-via

[ln-principle-of-least-privilege]: /learn/principle-of-least-privilege

[xt-wiki-cidr]: https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing

[xt-wiki-deny-by-default]: https://en.wikipedia.org/wiki/Fail-safe

[docs-tests]: /docs/reference/syntax/policy-file#tests
