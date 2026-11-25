---
title: "Connect GitHub CI/CD workflows to private infrastructure without public exposure: Option 1: Use the JSON editor"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connect GitHub CI/CD workflows to private infrastructure without public exposure: Option 1: Use the JSON editor."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure-3.md
---

# Connect GitHub CI/CD workflows to private infrastructure without public exposure

> Source: https://tailscale.com/docs/solutions/connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect GitHub CI/CD workflows to private infrastructure without public exposure: Option 1: Use the JSON editor.

## Option 1: Use the JSON editor

To use the JSON editor, select JSON editor at the top of the [Access controls](https://console.tailscale.com/admin/acls) page.

First, define the tag owner for the CI runners. Locate the tagOwners section or create it if it doesn't exist. Add the ci tag with an empty owner. By default, [Owners, Admins, and Network admins](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) can apply tags without explicit ownership.

```json
"tagOwners": {
  "tag:ci": [], // No owners, so Owners, Admins, and Network admins can apply the tag
  // Other tag definitions
}
```

[Owners, Admins, and Network admins](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) can manually tag devices with tag:ci if needed.

Next, create access rules for the CI runners. In the grants section, add rules that define what your GitHub runners can access. Start with a basic rule that lets CI runners to communicate with all devices in your tailnet:

```json
"grants": [
  {
    "src": ["tag:ci"],
    "dst": ["*"],
    "ip": ["*"]
  },
  // Other access rules
]
```

This grant lets devices using the tag:ci identity access any other devices. This is a lenient policy for demonstration only. Do not use this access control policy in production environments.

> Warning:
>
> For production environments, you should restrict access further. Here's an example that limits CI runners to specific resources:
>
> ```json
> "grants": [
>   {
>     "src": ["tag:ci"],
>     "dst": ["tag:prod-db"],
>     "ip": ["5432"]
>   },
>   {
>     "src": ["tag:ci"],
>     "dst": ["tag:staging-api"],
>     "ip": ["443", "8080"]
>   },
>   // Other access rules
> ]
> ```
>
> These example grants let CI runners access PostgreSQL databases tagged with tag:prod-db on port 5432 and staging APIs tagged with tag:staging-api on ports 443 and 8080. Adjust these rules based on your infrastructure and security requirements.

Save your policy file changes. The admin console validates the syntax and applies the new rules immediately.

## Option 2: Use the visual editor

To use the visual editor, select Visual editor at the top of the [Access controls](https://console.tailscale.com/admin/acls) page.

Select the Tags tab, then Create tag.

Set the tag name to ci and add a note explaining what the tag is for (CI/CD runners). You don't need specify any owners here; leave the owner list empty. By default, [Owners, Admins, and Network admins](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) can apply tags without explicit ownership.

Then, select Save tag.

Next, create access rules for your CI runners.

Select the General access rules tab, then Add rule.

Set the source to tag:ci, the destination to All users and devices, and the port and protocol to All ports and protocols. Optionally, add a note to explain what the access rule is for. Then, select Save grant.

This grant lets devices using the tag:ci identity access any other devices.

> Warning:
>
> This is a lenient policy for demonstration only. Do not use this access control policy in production environments.

You've set up the appropriate permissions for your tailnet. Next you'll use the ci tag you created to configure a Tailscale OAuth client to create on-demand authentication for your workflow.
