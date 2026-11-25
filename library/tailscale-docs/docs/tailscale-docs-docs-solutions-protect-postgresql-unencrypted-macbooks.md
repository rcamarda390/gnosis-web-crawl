---
title: "Protect production PostgreSQL databases from unencrypted MacBooks"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/protect-postgresql-unencrypted-macbooks.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Protect production PostgreSQL databases from unencrypted MacBooks."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-protect-postgresql-unencrypted-macbooks-2.md
---

# Protect production PostgreSQL databases from unencrypted MacBooks

> Source: https://tailscale.com/docs/solutions/protect-postgresql-unencrypted-macbooks.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Protect production PostgreSQL databases from unencrypted MacBooks.

Last validated Jan 13, 2026

Production database access typically requires encrypted devices, but development teams often include members whose MacBooks don't yet meet encryption requirements. Security policies force a binary choice: grant full access or deny it completely. Teams end up choosing between blocking critical work or creating security exceptions that undermine compliance.

Tailscale's [conditional routing][docs-via] solves this dilemma by routing database traffic [based on device encryption status][docs-device-posture]. Unencrypted MacBooks don't get denied access. Their [PostgreSQL][xt-postgresql] connections go through security gateways ([subnet routers][docs-subnets]) that can apply enhanced logging and controls. Encrypted devices connect directly for optimal performance, while unencrypted devices maintain connectivity through monitored paths.

When you finish this guide, you'll have an automatic PostgreSQL routing system that maintains connectivity for all developers while applying security controls proportional to device compliance status.

> Tip:
>
> The examples in this guide use a security gateway pattern for engineering teams using MacBooks to access production PostgreSQL databases. You can use this pattern to create other security gateway patterns for other teams or use cases.

## Prerequisites

Before you begin, make sure you have:

* A Tailscale account. [Create a free Personal account](https://login.tailscale.com/start) if you don't have one already.
* [Admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) privileges to modify the tailnet policy file and manage device tags.
* An understanding of [tailnet policy file syntax][docs-tailnet-policy-syntax], particularly the grants, postures, and tagOwners sections.
* At least one Linux server that can function as a [subnet router][docs-subnets] for your database monitoring gateway infrastructure.
* Production PostgreSQL databases.
* The Tailscale client is installed and running on your server. Follow the [Install Tailscale on Linux][docs-install-linux] instructions to install the Tailscale client.
* Test devices with different encryption characteristics (each with a Tailscale client installed and running):
  * At least one MacBook with [FileVault][xt-filevault] encryption enabled and macOS Ventura 13.4 or later.
  * At least one MacBook with FileVault encryption disabled for testing routing behavior.
* (Optional) PostgreSQL client tools are installed on your test devices for connection verification.

## Step 1: Define device encryption requirements

The first step is to define the device encryption requirements using [device posture policies][docs-device-posture]. These policies establish which MacBooks qualify for direct database access versus gateway routing by evaluating [FileVault][xt-filevault] encryption status (and other security attributes that Tailscale can detect on connected devices).

Disk encryption status relies on the [mobile device management (MDM) integration][docs-device-posture-mdm] you are using:

| Integration                     | Attribute key                       |
| ------------------------------- | ----------------------------------- |
| [Jamf Pro][docs-jamf-pro]       | jamfPro:fileVaultStatus           |
| [SentinelOne][docs-sentinelone] | sentinelOne:encryptedApplications |

To get started, open your [tailnet policy file][docs-tailnet-policy-file] from the admin console. Then, locate the postures section in your tailnet policy file (or create it if it doesn't exist) and add the posture definition that applies to your devices:

Jamf Pro example:

```json
"postures": {
  "posture:encryptedMacBook": [
    "node:os == 'macos'",
    "node:osVersion >= '13.4.0'",
    "node:tsReleaseTrack == 'stable'",
    "jamfPro:fileVaultStatus == 'ALL_ENCRYPTED'"
  ]
}
```

SentineOne example:

```json
"postures": {
  "posture:encryptedMacBook": [
    "node:os == 'macos'",
    "node:osVersion >= '13.4.0'",
    "node:tsReleaseTrack == 'stable'",
    "sentinelOne:encryptedApplications == true"
  ]
}
```

\[Missing snippet: visual\_policy\_editor.mdx]
