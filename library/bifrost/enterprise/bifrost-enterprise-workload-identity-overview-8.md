---
title: "Workload Identity: What Bifrost checks on every request"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/workload-identity/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Workload Identity: What Bifrost checks on every request."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-workload-identity-overview.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-workload-identity-overview-7.md
---

# Workload Identity

> Source: https://docs.getbifrost.ai/enterprise/workload-identity/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Workload Identity: What Bifrost checks on every request.

## What Bifrost checks on every request

1. The token comes from a source Bifrost trusts: its iss matches a trusted issuer's URL exactly, or your Entra tenant.
2. It is addressed to Bifrost: its audience is one the source is configured with.
3. It belongs to a workload. A generic issuer takes only tokens whose workload ID is mapped, or that pass its rule when it has one. Entra takes only app-only tokens. Anything else, including a person's token, is left to the normal sign-in path, even when the same identity provider runs your SSO.
4. The signature verifies against the source's published keys, and the token is unexpired and valid for no longer than the source's lifetime cap (24 hours by default).
5. A mapping exists for the token's identity, it is turned on, and its source hasn't changed since it was made.
6. The request runs as the mapped service account. The token is removed from the request, so it is never forwarded to a provider.

> [!NOTE]
>
> Tokens are verified on every request and are never stored. A workload's access ends when its token expires and it can't get a new one, or as soon as you turn off or disconnect its mapping.

## Responses

| Status | When |
| - | - |
| 400 | A virtual key was sent together with a workload token. Send one credential. |
| 401 | The token is invalid: bad signature, expired, issued for another audience, or valid for longer than the source's lifetime cap. Get a new token. |
| 403 | The token is valid, but no service account is mapped to it, the mapping or issuer is turned off, the issuer changed since the mapping was made, or the service account was deleted. An admin needs to act. |
| 503 | Bifrost couldn't fetch the source's signing keys. Retry after the Retry-After delay. |

## MCP gateway

Workload tokens work on /mcp too, governed by the service account's access profile like any other request. When the MCP gateway's auth mode is OAuth only, it accepts only tokens Bifrost issued, so workload tokens are refused there.

## Permissions

| Action | Permission |
| - | - |
| View a service account's workload identities | Users → View |
| Add, change or disconnect a mapping, and search Entra for workloads | User Provisioning → UpdateWorkloadIdentities |
| Add, change or test trusted issuers | User Provisioning → Update |

A mapping lets whoever holds the workload's token act as the service account, so it has its own permission. Admins have it by default; grant it to other roles explicitly. Users → Update alone is not enough.
