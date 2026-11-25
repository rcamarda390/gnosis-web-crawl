---
title: "Protect production PostgreSQL databases from unencrypted MacBooks: Step 1: Define device encryption requirements (cont. "
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/protect-postgresql-unencrypted-macbooks.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Protect production PostgreSQL databases from unencrypted MacBooks: Step 1: Define device encryption requirements (cont. ."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-protect-postgresql-unencrypted-macbooks.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-protect-postgresql-unencrypted-macbooks-3.md
---

# Protect production PostgreSQL databases from unencrypted MacBooks

> Source: https://tailscale.com/docs/solutions/protect-postgresql-unencrypted-macbooks.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Protect production PostgreSQL databases from unencrypted MacBooks: Step 1: Define device encryption requirements (cont. .

## Step 1: Define device encryption requirements (cont. 1)

This encryptedMacBook posture policy validates that devices run macOS Ventura 13.4.0 or later, use stable [Tailscale releases][docs-tailscale-releases], and have FileVault disk encryption enabled. All conditions must evaluate to true for a MacBook to be compliant with this posture and qualify for direct database access. MacBooks that fail any condition in the posture definition will not match grants requiring that posture, causing them to fall through to other applicable grants that route through monitoring infrastructure.

Save the policy file to apply the posture definition to your tailnet.

After you define the encryption requirements, you can create a tag for the database monitoring gateway.

## Step 2: Create an identity for the security gateway and databases

In this step, you'll set up identifiers for the working parts of the system, including the security gateway, the developers using MacBooks, and the databases. You'll use [tags][docs-tags] for the database monitoring gateway and the databases because they're service-based. And you'll use a group for the developers.

First, create the tag-based identities for the security gateway and the databases. You do this by defining tagOwners in the tailnet policy file. Tag owners can apply tags to devices and manage the lifecycle of tagged infrastructure.

Locate the tagOwners section in your tailnet policy file (or create it if it doesn't exist) and define the tag for your database monitoring gateway:

```json
"tagOwners": {
  "tag:db-gateway": ["security-admin@yourcompany.com"]
}
```

\[Missing snippet: visual\_policy\_editor.mdx]

Then, define the tag for the databases:

```json
"tagOwners": {
  "tag:prod-database": ["security-admin@yourcompany.com"]
}
```

\[Missing snippet: visual\_policy\_editor.mdx]

> Tip:
>
> In this example, only the user with the email address security-admin@yourcompany.com can manage the tag:db-gateway and tag:prod-database tags. However, you can add multiple users, groups, or even other tags as tag owners depending on your needs.

Next, use the [Tailscale CLI][docs-cli] to assign the tag:db-gateway tag to the monitoring gateway server by running the following command from the monitoring gateway server:

```shell
sudo tailscale login --advertise-tags=tag:db-gateway
```

This command assigns the tag:db-gateway tag to the monitoring gateway server.

You've configured the tag. Now you'll create a group for your team so you can manage permissions for your developers from a single place.

## Step 3: Create an identity for your development team

In this step, you'll create a group for your development team that you can use to identify the developers in your tailnet without referencing each of their email addresses.

In the tailnet policy file, create a group named group:developers and add the email addresses of the developers to the group. This example uses two email addresses, but you can add as many as you need.

```json
"groups": {
  "group:developers": ["user1@yourcompany.com", "user2@yourcompany.com"]
}
```

\[Missing snippet: visual\_policy\_editor.mdx]

Save the policy file to apply the group definition to your tailnet.

After you create the group, you can configure conditional database grants.
