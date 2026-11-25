---
title: "Tailscale Services: Set up automatic approval"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-services.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale Services: Set up automatic approval."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services-5.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services-7.md
---

# Tailscale Services

> Source: https://tailscale.com/docs/features/tailscale-services.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale Services: Set up automatic approval.

## Set up automatic approval

Tailscale clients can advertise new Service hosts, but administrators must approve or deny new advertisements (similar to [subnet route approval][docs-subnets-approve]). You can set auto-approval policies to enable certain clients, users, or tags to automatically advertise and approve new hosts for a specific Service or group of Services.

1. Go to the [Access controls](https://console.tailscale.com/admin/acls) page of the admin console.
2. Create an auto-approval policy to approve new hosts for an individual Tailscale Service or groups of Tailscale Services (defined by a [tag][docs-tags]). The following shows an example:

   ```json
   "autoApprovers": {
     "services": {
       "svc:<service-name>": ["tag:server"],
       "tag:prod-service": ["tag:prod-infra"]
     },
   },
   ```

   \[Missing snippet: visual\_policy\_editor.mdx]

The example creates an auto-approval rule for Tailscale clients tagged with the tag:server to advertise new Service Proxies, for the Tailscale Service svc:<service-name>. Additionally, it specifies that Tailscale clients with the tag tag:prod-infra can advertise new Service Proxies, and automatically receive approval, for Tailscale Services with the tag tag:prod-service.

## Validate your Service

You can validate that your Service successfully advertised locally, and that it passed validation. To do this, run the following [tailscale status][docs-tailscale-status] command and pass its output to the [jq][xt-jq] command-line JSON processor:

```shell
tailscale status --json | jq '.Self.CapMap."service-host"'
```

The jq output should show the service-host status.

#### Configure Service access

You can use a Tailscale Service as a destination in [grant][docs-grants] access control policies.

1. Go to the [Access controls](https://console.tailscale.com/admin/acls) page of the admin console.
2. Create a grant rule that grants access to your Service. For example, this grant uses svc:web-server a destination, on port 443, with access granted to "autogroup:member.

```json
{
  "src":  ["autogroup:member"],
  "dst":  ["svc:web-server"],
  "ip": ["443"],
},
```

\[Missing snippet: visual\_policy\_editor.mdx]

> Tip:
>
> You can also reference groups of Tailscale Services using a tag you've assigned to each Service. This example grants access to a group of production Services with access to the Service svc:database.
>
> ```json
> {
>   "src":  ["tag:prod-service"],
>   "dst":  ["svc:database"],
>   "ip": ["5432"],
> },
> ```

## Use access control tests

Tailscale Services resources are valid accept or deny destinations in [access control tests][docs-policy-syntax-tests].

## Check availability

To check the availability of your Service, you can use the [Services](https://console.tailscale.com/admin/services) page of the admin console.

1. Open the [Services](https://console.tailscale.com/admin/services) page of the Tailscale admin console.
2. Within the Advertised section, you should find your Tailscale Service listed with configured endpoints.

## Reference

This section provides reference information about Tailscale Services, including endpoint types and service states.
