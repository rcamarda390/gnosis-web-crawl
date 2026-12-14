---
title: "Vertex AI: Verify (AWS)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Vertex AI: Verify (AWS)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-10.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-12.md
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Vertex AI: Verify (AWS).

## Verify (AWS)

From inside the Bifrost pod, confirm the AWS identity is the expected role:

```bash theme={null}
kubectl exec -n NAMESPACE POD_NAME -- aws sts get-caller-identity
# "Arn": "arn:aws:sts::AWS_ACCOUNT_ID:assumed-role/BIFROST_ROLE_NAME/..."
```

Then send a request through Bifrost to a Vertex model (e.g., vertex/gemini-2.5-flash). In GCP, the Cloud Audit Log entry for the Vertex call identifies the caller under protoPayload.authenticationInfo. With direct access and the google.subject=assertion.arn mapping above, principalSubject is principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/arn:aws:sts::AWS_ACCOUNT_ID:assumed-role/BIFROST_ROLE_NAME/SESSION. With impersonation, principalEmail is the service account email and the federated AWS identity appears as principalSubject inside serviceAccountDelegationInfo[]. The principalSet://.../attribute.aws_role/... form from Step 3 is the IAM binding target and does not appear as the logged identity.

## Troubleshooting (AWS)

| Symptom | Likely Cause | Fix |
| - | - | - |
| aws credentials: ... no EC2 IMDS role found or failed to refresh cached credentials | No IAM role reaches the pod | Check the IRSA annotation or the Pod Identity association (Step 4); aws sts get-caller-identity inside the pod must succeed |
| aws region could not be determined | Neither AWS_REGION nor instance metadata is available | Set aws_region in the key, or AWS_REGION in the pod environment |
| invalid_grant / The audience in the token does not match during the exchange | Wrong audience | Copy the provider resource name exactly (Step 2); it starts with //iam.googleapis.com/ |
| The given credential is rejected by the attribute condition | The AWS role name does not match the provider condition | Align --attribute-condition with the role attached to the pod |
| 403 Permission 'iam.serviceAccounts.getAccessToken' denied | Missing impersonation grant | Run the add-iam-policy-binding ... roles/iam.workloadIdentityUser command from Step 3, Option B |
| 403 Forbidden from Vertex API | The principal or service account lacks Vertex permissions | Grant roles/aiplatform.user per Step 3 |
| Requests succeed but as the node role (Bifrost older than this feature) | An external_account JSON with "environment_id": "aws1" was resolved by Google's library, which reads instance metadata | Upgrade; current Bifrost resolves that JSON through the AWS SDK chain, or switch the key to aws_workload_identity |

## Beta Headers

For Anthropic models on Vertex AI, Bifrost validates anthropic-beta headers and drops unsupported headers from the request.

Supported: computer-use-*, compact-*, context-management-*, interleaved-thinking-*, context-1m-*

Not supported: structured-outputs-*, advanced-tool-use-*, mcp-client-*, prompt-caching-scope-*, files-api-*, skills-*, fast-mode-*, redact-thinking-*

You can override these defaults per provider via the Beta Headers tab in provider configuration or via [beta_header_overrides](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md). See the full support matrix in the [Anthropic provider docs](by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic.md).

Vertex AI Beta Headers configuration tab showing supported and unsupported Anthropic beta features with override options

## 1. Chat Completions
