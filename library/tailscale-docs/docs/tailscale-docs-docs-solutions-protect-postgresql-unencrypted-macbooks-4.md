---
title: "Protect production PostgreSQL databases from unencrypted MacBooks: Step 5: Start the security gateway (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/protect-postgresql-unencrypted-macbooks.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Protect production PostgreSQL databases from unencrypted MacBooks: Step 5: Start the security gateway (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-protect-postgresql-unencrypted-macbooks.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-protect-postgresql-unencrypted-macbooks-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-protect-postgresql-unencrypted-macbooks-5.md
---

# Protect production PostgreSQL databases from unencrypted MacBooks

> Source: https://tailscale.com/docs/solutions/protect-postgresql-unencrypted-macbooks.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Protect production PostgreSQL databases from unencrypted MacBooks: Step 5: Start the security gateway (cont. 1).

## Step 5: Start the security gateway (cont. 1)

After you deploy the database monitoring gateway, you can verify that the database routing behavior is working as expected by testing the connection path from an encrypted and an unencrypted MacBook.

## Step 6: Verify database routing behavior

With the database monitoring gateway infrastructure deployed, when a developer's MacBook attempts to access production PostgreSQL databases, Tailscale checks device attributes against posture:encryptedMacBook. If the device uses encryption, the first grant matches, granting direct database access. If the device is unencrypted, the first grant fails, and the second grant matches, routing the traffic through the monitoring gateway. Let's test this behavior.

First, identify an encrypted MacBook that meets all requirements in your posture:encryptedMacBook definition. Verify its compliance status by running the [tailscale status command][docs-cli] directly from the MacBook:

```shell
tailscale status --json | grep -E "(OS|Version|DiskEncrypted)"
```

Confirm that the output shows "OS": "macos", a version number of 13.4.0 or higher, and "DiskEncrypted": true.

Then, check the connection path to confirm it bypasses the monitoring gateway:

```shell
tailscale ping <database-name>.<tailnet-name>.ts.net
```

Replace <database-name> and <tailnet-name> with the actual values of your production database and tailnet name.

Look for direct connectivity to the production database without intermediate hops through the monitoring gateway server. The tailscale ping result should show a direct path to your database infrastructure.

Next, from an unencrypted MacBook (one with FileVault disabled), attempt to access the same production database, then verify that PostgreSQL traffic routes through your monitoring gateway infrastructure by checking the connection path:

```shell
tailscale ping <database-name>.<tailnet-name>.ts.net
```

The tailscale ping result should show connectivity through your monitoring gateway server rather than direct connectivity. This confirms that unencrypted MacBooks route through the monitoring infrastructure as intended.

## Conclusion

You've implemented device encryption-based database routing that automatically enforces security boundaries while maintaining PostgreSQL access for development teams. The system evaluates MacBook encryption status and routes traffic through appropriate network paths without manual intervention.

The final version of your tailnet policy file should look like this:

```json
"postures": {
  "posture:encryptedMacBook": [
    "node:os == 'macos'",
    "node:osVersion >= '13.4.0'",
    "node:tsReleaseTrack == 'stable'",
    "node:diskEncrypted == true"
  ]
}
"tagOwners": {
  "tag:db-gateway": ["security-admin@yourcompany.com"],
  "tag:prod-database": ["security-admin@yourcompany.com"]
}
"groups": {
  "group:developers": ["user1@yourcompany.com", "user2@yourcompany.com"]
}
"grants": [
  {
    "src": ["group:developers"],
    "dst": ["tag:prod-database"],
    "srcPosture": ["posture:encryptedMacBook"]
  },
  {
    "src": ["group:developers"],
    "dst": ["tag:prod-database"],
    "via": ["tag:db-gateway"]
  }
]
```

\[Missing snippet: visual\_policy\_editor.mdx]
