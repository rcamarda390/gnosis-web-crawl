---
title: "Secret Management: Rotating secrets"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/secret-management.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Secret Management: Rotating secrets."
relates_to: ["bifrost-enterprise-secret-management", "bifrost-enterprise-secret-management-3"]
---

# Secret Management

> Source: https://docs.getbifrost.ai/enterprise/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Secret Management: Rotating secrets.

## Rotating secrets

Update the value in your secret manager - no Bifrost restart needed. Bifrost checks for updated secrets every hour in the background and picks up the new value automatically.

To apply a rotation immediately, call `POST /api/vault/flush-cache`. The endpoint requires a management bearer token and, in a [clustered deployment](/enterprise/clustering), broadcasts the flush to all peers automatically.

Full details in the [API reference](/api-reference/vault/flush-vault-secret-cache).

***

## Troubleshooting

**Bifrost fails to start with "vault: ping failed"**

The backend is unreachable or credentials are invalid. Check network connectivity, verify the IAM role / token has read permissions on the configured prefix, and confirm the region / address / project ID are correct.

**Secret field is empty after save**

The reference was saved but the backend returned nothing. Verify the secret exists at that exact path and the credentials have `GetSecretValue` / `secretAccessor` / `read` permission on it.

**New values aren't being pushed to the vault**

`access_mode` must be `read_and_write`. The default `read_only` mode never writes to the backend.

**Old value still in use after rotation**

Flush the cache via `POST /api/vault/flush-cache`. If the issue persists, confirm the new version is active in the backend and not still pending.

**"vault: not enabled" from the flush-cache endpoint**

`vault_store.enabled` is `false` or the block is missing from `config.json`. Fix the config and restart.

***

## Next steps

* [Audit Logs](/enterprise/audit-logs) - use vault-backed keys for HMAC audit log signing
* [Clustering](/enterprise/clustering) - cache flushes broadcast to all cluster peers automatically
* [AWS deployment guide](/deployment-guides/enterprise/aws) - set up IRSA for keyless Secrets Manager access
* [GCP deployment guide](/deployment-guides/enterprise/gcp) - set up Workload Identity for keyless Secret Manager access

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
