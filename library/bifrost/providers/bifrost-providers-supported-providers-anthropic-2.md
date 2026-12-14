---
title: "Anthropic: Workload Identity Federation"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/anthropic.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Anthropic: Workload Identity Federation."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic-3.md
---

# Anthropic

> Source: https://docs.getbifrost.ai/providers/supported-providers/anthropic.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Anthropic: Workload Identity Federation.

## Workload Identity Federation

A key can authenticate without an API key by exchanging an OIDC identity token issued to the workload, such as a Kubernetes projected service account token, for a short-lived Anthropic access token. Bifrost caches the access token and exchanges again before it expires.

Before configuring Bifrost, register the federation issuer and create a service account and federation rule in the Claude Console. See Anthropic's [Workload Identity Federation guide](https://platform.claude.com/docs/en/manage-claude/workload-identity-federation).

> [tab] Web UI
>
> 1. Add or edit an Anthropic key and open the Workload Identity tab.
> 2. Enter the Federation Rule ID, Organization ID and Service Account ID. Set Workspace ID when the rule spans several workspaces.
> 3. Under Identity Token Source, choose Token File and enter the token's path, or choose Token and paste the token.
> 4. Save the key.

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "anthropic": {
>       "keys": [
>         {
>           "name": "anthropic-wif",
>           "models": ["*"],
>           "weight": 1.0,
>           "anthropic_key_config": {
>             "workload_identity": {
>               "federation_rule_id": "env.ANTHROPIC_FEDERATION_RULE_ID",
>               "organization_id": "env.ANTHROPIC_ORGANIZATION_ID",
>               "service_account_id": "env.ANTHROPIC_SERVICE_ACCOUNT_ID",
>               "identity_source": {
>                 "type": "file",
>                 "path": "/var/run/secrets/anthropic.com/token"
>               }
>             }
>           }
>         }
>       ]
>     }
>   }
> }
> ```
>
> For a token supplied directly, use "identity_source": {"type": "inline", "token": "env.ANTHROPIC_IDENTITY_TOKEN"}.

## Workload Identity Federation (cont. 1)

> [tab] Go SDK
>
> ```go theme={null}
> case schemas.Anthropic:
> 	return []schemas.Key{{
> 		Name:   "anthropic-wif",
> 		Models: []string{"*"},
> 		Weight: 1.0,
> 		AnthropicKeyConfig: &schemas.AnthropicKeyConfig{
> 			WorkloadIdentity: &schemas.AnthropicWorkloadIdentityConfig{
> 				FederationRuleID: *schemas.NewSecretVar("env.ANTHROPIC_FEDERATION_RULE_ID"),
> 				OrganizationID:   *schemas.NewSecretVar("env.ANTHROPIC_ORGANIZATION_ID"),
> 				ServiceAccountID: *schemas.NewSecretVar("env.ANTHROPIC_SERVICE_ACCOUNT_ID"),
> 				IdentitySource: &schemas.IdentitySource{
> 					Type: schemas.IdentitySourceFile,
> 					Path: schemas.NewSecretVar("/var/run/secrets/anthropic.com/token"),
> 				},
> 			},
> 		},
> 	}}, nil
> ```

On Kubernetes, run the Bifrost pod as the service account the rule matches and project a token with the rule's audience.

```yaml theme={null}
spec:
  serviceAccountName: bifrost
  volumes:
    - name: anthropic-token
      projected:
        sources:
          - serviceAccountToken:
              audience: https://api.anthropic.com
              expirationSeconds: 600
              path: token
  containers:
    - name: bifrost
      volumeMounts:
        - name: anthropic-token
          mountPath: /var/run/secrets/anthropic.com
          readOnly: true
```
