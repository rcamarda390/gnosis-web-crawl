---
title: "Workload Identity: Map a workload to a service account"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/workload-identity/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Workload Identity: Map a workload to a service account."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-workload-identity-overview.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-workload-identity-overview-6.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-workload-identity-overview-8.md
---

# Workload Identity

> Source: https://docs.getbifrost.ai/enterprise/workload-identity/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Workload Identity: Map a workload to a service account.

## Map a workload to a service account

1. Open the service account's Workload identities tab

Under Governance → Users, select the service account. Open Workload identities; when the sheet is narrow, it sits in the overflow menu at the end of the tab bar.

Service account detail sheet with the tab overflow menu open, showing Business Units and Workload identities

The Workload identities tab appears only on service accounts.

2. Choose where the token comes from

Select Add workload identity. Token from lists every trusted issuer that is turned on, by name, and Azure workload identity federation when your SSO is Entra.

Add workload identity form with the Token from dropdown open, listing Azure workload identity federation, AWS prod and GitHub Actions

Token from lists every source Bifrost can accept tokens from.

If no source is set up yet, the form says so instead of showing the list.

3. Identify the workload

Enter the value the token carries:

| Token from | Field | Enter |
| - | - | - |
| An AWS issuer | IAM role or user ARN | The ARN exactly as IAM shows it, such as arn:aws:iam::123456789012:role/payments-batch. |
| A Generic OIDC issuer | Workload identifier | The value of the issuer's workload ID claim, such as a client ID or a sub. |
| Azure workload identity federation | Workload | Pick the managed identity or app from Entra, or select Enter an object ID instead and paste its service principal's object ID. |

Name is optional and defaults to the workload's name. Select Add.

The workload can call Bifrost straight away, and its requests appear in the logs under the service account.

* Turn a mapping off with its Enabled switch to stop accepting the workload's tokens without losing the mapping.
* Disconnect a workload from its row menu to remove the mapping. Deleting a service account removes all of its mappings.
* Automate mappings through the API at /api/governance/users/{user_id}/workload-identities. Mappings can't be set in config.json or Helm; trusted issuers can.

## Declarative configuration

Trusted issuers can live in config.json, or in Helm values under bifrost.scim.config, on the SSO provider under workloadIdentity.additionalTrustedIssuers.

```json theme={null}
{
  "scim_config": {
    "enabled": true,
    "provider": "okta",
    "config": {
      "issuerUrl": "https://acme.okta.com",
      "clientId": "env.OKTA_CLIENT_ID",
      "clientSecret": "env.OKTA_CLIENT_SECRET",
      "workloadIdentity": {
        "additionalTrustedIssuers": [
          {
            "name": "AWS prod",
            "kind": "aws",
            "issuerUrl": "https://<id>.tokens.sts.global.api.aws",
            "audiences": ["https://bifrost.example.com"]
          },
          {
            "name": "GitHub Actions",
            "kind": "generic",
            "issuerUrl": "https://token.actions.githubusercontent.com",
            "audiences": ["https://bifrost.example.com"],
            "identityClaim": "sub",
            "machineCheck": { "kind": "any" }
          },
          {
            "name": "Okta workloads",
            "kind": "generic",
            "issuerUrl": "https://acme.okta.com/oauth2/default",
            "audiences": ["api://bifrost"],
            "identityClaim": "cid",
            "machineCheck": { "kind": "sub_equals_claim", "claim": "cid" }
          }
        ]
      }
    }
  }
}
```

| Field | Notes |
| - | - |
| name, kind, issuerUrl, audiences | Required. kind is aws or generic. |
| identityClaim | Required for generic; AWS always uses sub. |
| machineCheck | Required for generic. {"kind": "any"} takes only tokens whose workload ID is mapped. A rule is sub_equals_claim, claim_equals or claim_prefix with its claim and, for the last two, a non-empty value. |
| maxLifetimeSeconds | Optional cap on a token's total lifetime, between 300 and 172800. The default is 24 hours. |
| disabled | Optional. true keeps the issuer and its mappings but refuses its tokens. |
