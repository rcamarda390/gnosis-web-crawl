---
title: "Protect production PostgreSQL databases from unencrypted MacBooks: Step 4: Set up conditional access policies"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/protect-postgresql-unencrypted-macbooks.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Protect production PostgreSQL databases from unencrypted MacBooks: Step 4: Set up conditional access policies."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-protect-postgresql-unencrypted-macbooks.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-protect-postgresql-unencrypted-macbooks-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-protect-postgresql-unencrypted-macbooks-4.md
---

# Protect production PostgreSQL databases from unencrypted MacBooks

> Source: https://tailscale.com/docs/solutions/protect-postgresql-unencrypted-macbooks.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Protect production PostgreSQL databases from unencrypted MacBooks: Step 4: Set up conditional access policies.

## Step 4: Set up conditional access policies

In this step, you will configure conditional grants that route database connections based on device encryption status.

[Grants][docs-grants] define access control policies that determine both what database resources developers can access and how their PostgreSQL traffic reaches those resources. By combining posture requirements with the via field, you can create grants that route database connections based on device encryption status.

First, locate the grants section in your tailnet policy file (or create it if it doesn't exist) and add the grant for encrypted MacBooks:

```json
"grants": [
  {
    "src": ["group:developers"],
    "dst": ["tag:prod-database"],
    "srcPosture": ["posture:encryptedMacBook"]
  }
]
```

\[Missing snippet: visual\_policy\_editor.mdx]

This grant provides direct PostgreSQL database access for development team members (group:developers) whose MacBooks meet the encrypted device posture requirements (posture:encryptedMacBook). The srcPosture field ensures only compliant devices match this grant, providing them with optimized routing that reduces latency and improves performance.

Then, add the fallback grant after the encrypted device grant:

```json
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

The second grant functions as a monitoring fallback that captures any development team PostgreSQL traffic not matched by the first grant. Because it lacks a srcPosture requirement, it matches devices regardless of encryption status. The [via][docs-via] field routes this traffic through the device tagged as the database gateway, where you can apply additional logging and controls.

Save and apply the policy changes to your tailnet.

## Step 4: Set up conditional access policies (cont. 1)

After you configure the grants, you can deploy the database monitoring gateway.

## Step 5: Start the security gateway

The database monitoring gateway is a [subnet router][docs-subnets] that intercepts and routes PostgreSQL traffic from unencrypted MacBooks. You must configure this server as a subnet router to handle traffic forwarding and then assign the tag:db-gateway to enable it for routing duty. The monitoring gateway server receives all PostgreSQL traffic from unencrypted MacBooks attempting to access production databases. Consider the network positioning, performance requirements, and logging capabilities of this server when selecting hardware and deployment locations.

> Note:
>
> Database monitoring gateways require subnet router functionality because they must forward PostgreSQL traffic between your tailnet and production database networks. Regular tailnet devices can only send and receive their own traffic. Subnet routers advertise additional network routes, enabling them to forward traffic on behalf of other devices.

First, choose a Linux server to function as your database monitoring gateway based on your network topology and expected PostgreSQL traffic volume. This server should have sufficient network capacity and storage for comprehensive database connection logging. Then, on the selected monitoring gateway server, enable [subnet router][docs-subnets] functionality and assign the database gateway [tag][docs-tags] by running:

```shell
sudo tailscale up --advertise-routes=<subnet-range> --advertise-tags=tag:db-gateway
```

Replace <subnet-range> with the actual subnet range (such as 10.0.100.0/24) that contains your production PostgreSQL databases. This advertises the database network to your tailnet and enables the server to forward traffic to those resources.

Then, approve the subnet routes in the admin console by navigating to the [Machines](https://console.tailscale.com/admin/machines) page, finding the monitoring gateway server, and enabling the advertised routes.
