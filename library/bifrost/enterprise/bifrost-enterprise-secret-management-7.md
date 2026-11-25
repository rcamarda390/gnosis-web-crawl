---
title: "Secret Management: Troubleshooting"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/secret-management.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Secret Management: Troubleshooting."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-secret-management.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-secret-management-6.md
---

# Secret Management

> Source: https://docs.getbifrost.ai/enterprise/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secret Management: Troubleshooting.

## Troubleshooting

Bifrost fails to start with "vault: ping failed"

The backend is unreachable or credentials are invalid. Check network connectivity, verify the IAM role / token has read permissions on the configured prefix, and confirm the region / address / project ID / vault URL are correct.

Bifrost fails to start with "vault: hashicorp kubernetes login"

The Kubernetes login was rejected or the token file could not be read. Confirm the role in kubernetes_role exists under the right mount (vault read auth/kubernetes/role/<name>), that bound_service_account_names and bound_service_account_namespaces match the pod's service account, and that the token file exists at kubernetes_token_path.

Bifrost fails to start with "vault: azure ping: DefaultAzureCredential: failed to acquire a token"

No credential in the chain could get a token. With Workload Identity, check that the pod carries the azure.workload.identity/use: "true" label (kubectl get pod <pod> -o yaml should show AZURE_FEDERATED_TOKEN_FILE), that the service account annotation holds the identity's client ID, and that the federated credential's subject is exactly system:serviceaccount:<namespace>:<service-account>. Also make sure AZURE_CLIENT_SECRET is not set in the pod (see the warning in the Azure tab).

Bifrost fails to start with "vault: azure ping" and a 403

The identity authenticated but cannot list secrets. Check that it has Key Vault Secrets User (or the List access policy) on the vault and that the vault's network rules allow Bifrost's egress.

Azure reference resolves to "secret not found"

The reference path was encoded to a different name than you expected. Reference your own secrets by their exact Key Vault name (vault.<secret-name>), with no /, _, or . in the path. See Azure Key Vault secret names.

Secret field is empty after save

## Troubleshooting (cont. 1)

The reference was saved but the backend returned nothing. Verify the secret exists at that exact path and the credentials have GetSecretValue / secretAccessor / read / Key Vault Get permission on it.

New values aren't being pushed to the vault

access_mode must be read_and_write. The default read_only mode never writes to the backend.

Old value still in use after rotation

Flush the cache via POST /api/vault/flush-cache. If the issue persists, confirm the new version is active in the backend and not still pending.

"vault: not enabled" from the flush-cache endpoint

vault_store.enabled is false or the block is missing from config.json. Fix the config and restart.

## Next steps

* [Audit Logs](by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md) - use vault-backed keys for HMAC audit log signing
* [Clustering](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md) - cache flushes broadcast to all cluster peers automatically
* [AWS deployment guide](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-enterprise-aws.md) - set up IRSA for keyless Secrets Manager access
* [GCP deployment guide](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-enterprise-gcp.md) - set up Workload Identity for keyless Secret Manager access
* [Azure deployment guide](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-enterprise-azure.md) - set up AKS Workload Identity for keyless Key Vault access
