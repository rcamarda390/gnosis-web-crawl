---
title: "AWS SigV4: Setup (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/aws-sigv4.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS SigV4: Setup (cont. 1)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-aws-sigv4.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-aws-sigv4-2.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-aws-sigv4-4.md
---

# AWS SigV4

> Source: https://docs.getbifrost.ai/mcp/auth/aws-sigv4.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS SigV4: Setup (cont. 1).

## Setup (cont. 1)

> [tab] Helm
>
> ```yaml theme={null}
> bifrost:
>   mcp:
>     enabled: true
>     clientConfigs:
>       - name: "agentcore"
>         connectionType: "http"
>         httpConfig:
>           url: "https://my-gateway-id.gateway.bedrock-agentcore.us-east-1.amazonaws.com/mcp"
>         authType: "aws_sigv4"
>         toolsToExecute: ["*"]
>         awsSigV4:
>           region: "us-east-1"
>           # roleArn: "arn:aws:iam::123456789012:role/agentcore-invoke"
>           # externalId: "env.AGENTCORE_EXTERNAL_ID"
> ```
>
> With EKS Pod Identity, associate the IAM role with the service account the Bifrost pods run as. Bifrost picks the credentials up from the pod without further settings.

| Field | Required | Description |
| - | - | - |
| aws_sigv4.region | Yes | The AWS region requests are signed for, such as us-east-1 or us-gov-west-1. It must be the region of the server. Supports env. and vault. references. |
| aws_sigv4.service | No | bedrock-agentcore (the default), aws-mcp, lambda or execute-api. See Choosing the service. |
| aws_sigv4.role_arn | No | An IAM role Bifrost assumes before signing. Left out, Bifrost signs with its own identity. Supports env. and vault. references. |
| aws_sigv4.external_id | No | The external ID the role's trust policy requires. Requires role_arn. Supports env. and vault. references. |
| aws_sigv4.session_name | No | The role session name, which shows up in CloudTrail: 2 to 64 letters, digits or +=,.@_-. Defaults to bifrost-session. Requires role_arn. Supports env. and vault. references. |

The external ID is always shown masked when you view the server. Other values given as env. or vault. references are shown masked too; values typed in directly are shown as you entered them.

## Headers on an AWS SigV4 server

You can still add static headers, and let callers forward headers through Allowed extra headers. Authorization and any header starting with X-Amz- can't be in either list, because the signature sets them.

## How signing works

Credentials. Bifrost looks up its AWS credentials the first time the server is used, in the same order as the AWS SDKs. With a role, it then assumes the role through AWS STS in the configured region. Both are cached and renewed shortly before they expire, so requests don't wait on AWS.

Each request is signed for the configured region and service, after every other header is set. The signature covers the method, the URL, the body and the headers that identify the request, so it can't be reused for another request or another host. Bifrost doesn't follow redirects from the server, since the signature is only valid for the original host.

When the server refuses a request, for example because the role lacks permission, the server's status shows AWS's reason. On a per-call connection, Bifrost renews its credentials and tries once more before reporting it, so a role whose permissions just changed recovers without an edit.

### OpenAPI servers

For an [OpenAPI server](by-subject/bifrost/mcp/bifrost-mcp-openapi-servers.md), the requests Bifrost sends to the API are signed. The OpenAPI document itself, when you give a spec URL, is fetched without a signature, so Bifrost's AWS identity is sent only to the API. A refusal from the API is returned to the model as the tool's result, as for any other API error.
