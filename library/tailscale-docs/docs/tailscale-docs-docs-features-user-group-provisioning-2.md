---
title: "User & group provisioning: Known Limitations"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/user-group-provisioning.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use User & group provisioning: Known Limitations."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-user-group-provisioning.md
---

# User & group provisioning

> Source: https://tailscale.com/docs/features/user-group-provisioning.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User & group provisioning: Known Limitations.

## Known Limitations

* A user suspended in a SCIM-integrated identity provider will remain logged into Tailscale, and maintain access to all of their nodes and permissions granted by access control policies. They will only lose access as their device keys expire and they are blocked from re-authenticating new sessions with the SCIM-integrated identity provider. Instead, disable the user in the SCIM-integrated identity provider to suspend them in Tailscale.
* For additional limitations, refer to the specific topics for each identity provider.

[ln-what-is-scim]: /learn/what-is-scim

[docs-policy-syntax-acls]: /docs/reference/syntax/policy-file#acls

[docs-access-control]: /docs/features/access-control/acls

[docs-invite-team-members]: /docs/features/sharing/how-to/invite-team-members

[docs-sso-entra-id-scim]: /docs/integrations/identity/entra/entra-id-scim

[docs-sso-google-sync]: /docs/integrations/google-sync

[docs-sso-okta-scim]: /docs/integrations/identity/okta/okta-scim

[docs-user-approval]: /docs/features/access-control/user-approval

[docs-user-roles]: /docs/reference/user-roles
