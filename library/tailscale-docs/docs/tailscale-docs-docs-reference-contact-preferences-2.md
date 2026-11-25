---
title: "Contact preferences: Setting the security issues email"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/contact-preferences.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Contact preferences: Setting the security issues email."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-contact-preferences.md
---

# Contact preferences

> Source: https://tailscale.com/docs/reference/contact-preferences.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Contact preferences: Setting the security issues email.

## Setting the security issues email

You need to be an [Owner or Admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) of a tailnet to update the security email.

1. Open the [Contact preferences](https://console.tailscale.com/admin/settings/contact-preferences) page in the admin console.

2. In the Security issues text box, enter an email address.

3. Select Save.

   You'll receive a verification URL at the new email address.

4. Follow the verification URL to confirm the email address. If the email address is not verified, Tailscale sends any new
   security issue emails to the last verified security issues email (or the tailnet owner email if there is no previously
   verified security issues email).

Once you have verified the new email address, Tailscale will use it to send future security issue emails.

## Setting the billing email

For information about updating your billing contact preference, refer to [Billing email][docs-billing-information-billing-email].

## Audit logging of contact preference updates and verification

In [configuration audit logging][docs-audit-logging], Tailscale records an action in your audit log whenever there's a change to a contact preference. Tailscale records the update and the verification.
The log entry will show who performed the action and when the action occurred. For a contact preference update, the log entry will also show both the new value and old value for the email address.

## Limitations

* While the account changes, configuration issues, security issues, and billing contacts can differ, each of them can
  have only one email. If you want multiple users to be notified, consider using an email group. For example, use
  security@example.com, instead of alice@example.com, for security issue notifications.
* The account changes, configuration issues, and security issues emails cannot be disabled or unsubscribed from. Since
  these are transactional emails, they will always be sent, even if you have unsubscribed from marketing emails.
  Similarly, if you are paying by invoice, you cannot disable or unsubscribe from billing notifications.

[co-pricing]: /pricing

[co-security-bulletins]: /security-bulletins

[docs-acls]: /docs/features/access-control/acls

[docs-audit-logging]: /docs/features/logging/audit-logging

[docs-billing-information-billing-email]: /docs/account/billing/modify-billing#change-the-billing-email-address

[docs-user-roles]: /docs/reference/user-roles
