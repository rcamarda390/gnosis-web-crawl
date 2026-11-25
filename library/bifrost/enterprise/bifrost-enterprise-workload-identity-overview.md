---
title: "Workload Identity"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/workload-identity/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Workload Identity."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-workload-identity-overview-2.md
---

# Workload Identity

> Source: https://docs.getbifrost.ai/enterprise/workload-identity/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Workload Identity.

> Let CI pipelines and cloud workloads call Bifrost with a short-lived token from their own platform, running as a service account, without storing a Bifrost virtual key.

A CI pipeline, an AKS service, an AWS Lambda or an internal batch job usually calls Bifrost with a virtual key. That key is a long-lived secret: someone has to store it in the workload, rotate it, and revoke it when it leaks.

With workload identity, service accounts don't need a virtual key. You map a workload to a service account, and the workload calls Bifrost with a short-lived token that its own platform already gives it, such as an Entra managed identity token, an AWS STS token or a GitHub Actions OIDC token. Bifrost checks that the token comes from a source you trust, finds the service account it is mapped to, and runs the request as that service account. The service account's access profile decides the models, MCP tools, budget and rate limits, and logs and audit entries name it.

> [!NOTE]
>
> Workload identity is about callers authenticating to Bifrost. It is separate from how Bifrost authenticates to model providers, such as IRSA or GKE Workload Identity for Bedrock and Vertex AI.

## How it works

```mermaid theme={null}
sequenceDiagram
    participant W as Workload<br/>(pipeline, pod, Lambda)
    participant P as Its platform<br/>(Entra, AWS STS, Okta, GitHub…)
    participant B as Bifrost
    participant SA as Service account<br/>+ access profile

    W->>P: Request a token addressed to Bifrost
    P-->>W: Short-lived signed token
    W->>B: POST /v1/chat/completions<br/>Authorization: Bearer <token>
    B->>B: Trusted source? Signature, audience, expiry valid?
    B->>B: Look up the mapping for the token's identity
    B->>SA: Run the request as the mapped service account
    SA-->>W: Response, governed by the access profile
```

Three pieces make this work:

| Piece | What it is | Where you set it |
| - | - | - |
| Token source | Who issues the tokens Bifrost accepts: a trusted issuer (an AWS account, Okta, Auth0, Keycloak, a Kubernetes cluster, GitHub Actions or any OIDC provider), or Azure workload identity federation when your SSO is Microsoft Entra. | User Provisioning, on the SSO provider |
| Service account | A non-human Bifrost user. Its access profile governs what the workload may do. | Governance → Users |
| Workload identity | A mapping from one workload, named by a claim in its token, to one service account. | The service account's Workload identities tab |

Workload identities only ever map to service accounts, never to people.

## How tokens map to service accounts

Each token source names the workload with one claim. That value is what you enter when you map the workload, and it decides which service account the request runs as.

| Token source | Claim that names the workload | Example value | Matched |
| - | - | - | - |
| AWS trusted issuer | sub, the IAM role or user ARN | arn:aws:iam::123456789012:role/payments-batch | Exactly |
| Generic OIDC trusted issuer | The workload ID claim you choose, such as cid, azp or sub | 0oa1b2c3d4e5f6g7h8i9 or repo:acme/payments:ref:refs/heads/main | Exactly |
| Azure workload identity federation | oid, the service principal's object ID | 6a1f0c3e-2b4d-4f8a-9c7e-5d3b2a1f0e9d | Ignoring case |

A workload maps to one service account, and several workloads can map to the same one. For example, the AKS pod, the Lambda and the deploy workflow behind one payments service can all run as a payments-api service account:

Service account detail sheet for payments-api showing the Workload identities tab with an Azure, an AWS and a GitHub Actions workload mapped

One service account with three workloads mapped to it, one from each kind of token source.
