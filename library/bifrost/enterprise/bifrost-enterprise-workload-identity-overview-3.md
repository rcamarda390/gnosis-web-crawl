---
title: "Workload Identity: Set up a token source (cont. 2)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/workload-identity/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Workload Identity: Set up a token source (cont. 2)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-workload-identity-overview.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-workload-identity-overview-2.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-workload-identity-overview-4.md
---

# Workload Identity

> Source: https://docs.getbifrost.ai/enterprise/workload-identity/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Workload Identity: Set up a token source (cont. 2).

## Set up a token source (cont. 2)

> > Do this once per AWS account, in the IAM console under Account settings → Outbound web identity federation, or with the AWS CLI:
> >
> > ```bash theme={null}
> > aws iam enable-outbound-web-identity-federation
> > ```
> >
> > AWS returns the account's issuer URL, of the form https://<id>.tokens.sts.global.api.aws. Read it again at any time with aws iam get-outbound-web-identity-federation-info.
> >
> > 2. Add the account as a trusted issuer
> >
> > Add an issuer with the AWS kind, a name such as AWS prod, the account's issuer URL, and Bifrost's URL as the audience. Select Test, then save the provider.
> >
> > Expanded AWS trusted issuer named AWS prod, with its issuer URL and the audience https://bifrost.example.com
> >
> > An AWS account trusted as an issuer. The AWS kind always names a workload by the token's sub claim.
> >
> > 3. Let the role request tokens
> >
> > Add sts:GetWebIdentityToken to the policy of the role the workload runs as: the Lambda execution role, ECS task role, EC2 instance profile or EKS pod role.
> >
> > ```json theme={null}
> > {
> >   "Version": "2012-10-17",
> >   "Statement": [{ "Effect": "Allow", "Action": "sts:GetWebIdentityToken", "Resource": "*" }]
> > }
> > ```
> >
> > 4. Map the role to a service account
> >
> > Add a workload identity with your AWS issuer and the IAM role or user ARN exactly as IAM shows it, including the case of the name.
> >
> > Add workload identity form with Token from set to AWS prod, IAM role or user ARN arn:aws:iam::123456789012:role/payments-batch and name payments-batch Lambda
> >
> > Mapping an IAM role to a service account.
> >
> > Use the role's ARN, not a role session's. aws sts get-caller-identity run inside a role prints a session ARN such as arn:aws:sts::123456789012:assumed-role/payments-batch/session; Bifrost refuses it and tells you which role's ARN to copy from the IAM console.
> >
> > 5. Call Bifrost from the workload
> >

## Set up a token source (cont. 3)

> > The workload requests a token from a regional STS endpoint and sends it as the bearer token:
> >
> > ```python theme={null}
> > import boto3
> > import requests
> >
> > sts = boto3.client("sts", region_name="us-east-1")
> > token = sts.get_web_identity_token(
> >     Audience=["https://bifrost.example.com"],
> >     SigningAlgorithm="RS256",
> >     DurationSeconds=300,
> > )["WebIdentityToken"]
> >
> > requests.post(
> >     "https://bifrost.example.com/v1/chat/completions",
> >     headers={"Authorization": f"Bearer {token}"},
> >     json={"model": "openai/gpt-4o-mini", "messages": [{"role": "user", "content": "ping"}]},
> > )
> > ```
> >
> > Request a new token before the current one expires. GetWebIdentityToken is not available on the global STS endpoint, and needs a recent AWS SDK.
> >
> > * A recreated role has the same ARN. If a role is deleted and another is created with the same name, its tokens match the same mapping. Disconnect the mapping when you retire a role.
> > * Once roles are mapped on an issuer, its URL can't change. Add a new account as another issuer.
>
> > [tab] Generic OIDC
> >
> > Any OIDC issuer can be a Generic OIDC trusted issuer, as long as it publishes a discovery document and signing keys Bifrost can reach. That covers identity providers with a client-credentials flow and platforms that hand their workloads an OIDC token. You choose the workload ID claim, the claim whose value names a workload, such as a client ID or sub. Its value is matched exactly, including case.
> >
> > 1. Make tokens addressed to Bifrost
> >
> > Configure the issuer so the workload's tokens carry Bifrost's URL, or another audience you choose, in aud, and a claim that names the workload.
> >
> > 2. Add the issuer
> >
> > Add an issuer with the Generic OIDC kind, the issuer URL exactly as tokens carry it in iss, the audience, and the Workload ID claim. Select Test, then save the provider.
> >
