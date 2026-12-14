---
title: "AWS SigV4"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/aws-sigv4.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS SigV4."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-aws-sigv4-2.md
---

# AWS SigV4

> Source: https://docs.getbifrost.ai/mcp/auth/aws-sigv4.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS SigV4.

> Connect to MCP servers and APIs that require AWS IAM, such as Amazon Bedrock AgentCore Gateway, by signing every request with the AWS identity Bifrost already runs as.

## Overview

Some MCP servers accept only requests signed with AWS credentials. Amazon Bedrock AgentCore Gateway with IAM inbound authorization is the common case, and the AWS MCP Server, Lambda function URLs and API Gateway APIs with IAM authorization work the same way. The AWS SigV4 auth type (aws_sigv4) covers them: Bifrost signs every request with [AWS Signature Version 4](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv.html), using the AWS identity of the environment it runs in.

* No keys to store. Bifrost uses the same AWS credentials as any AWS SDK in that environment: EKS Pod Identity, IAM roles for service accounts (IRSA), an EC2 instance profile, or AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY in its environment. Nothing secret is saved with the server.
* Another account's role. Bifrost can assume an IAM role first, for a server in a different AWS account, with an external ID when the role's trust policy asks for one.
* Every request is signed. A signature covers one request and is valid for a few minutes, so Bifrost signs each request, the tool list and tool calls included. Credentials are cached and renewed before they expire.
* One identity for every caller. Like [Headers](by-subject/bifrost/mcp/bifrost-mcp-auth-headers.md) or [OAuth 2.0](by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md), the server sees the same identity whoever calls the tool.

## Prerequisites

* An AWS identity where Bifrost runs. On EKS, Pod Identity or IRSA; on EC2 or ECS, the instance or task role; elsewhere, AWS credentials in Bifrost's environment.

* Permission to call the server. The identity, or the role Bifrost assumes, needs the IAM action the server checks. For AgentCore Gateway that is bedrock-agentcore:InvokeGateway:

  ```json theme={null}
  {
    "Version": "2012-10-17",
    "Statement": [
      {
        "Effect": "Allow",
        "Action": "bedrock-agentcore:InvokeGateway",
        "Resource": "arn:aws:bedrock-agentcore:us-east-1:123456789012:gateway/my-gateway-id"
      }
    ]
  }
  ```

* For a role in another account: the role's trust policy must allow Bifrost's identity to assume it, and Bifrost's identity needs sts:AssumeRole on the role.

* The server is reached over HTTP or SSE, or is an [OpenAPI server](by-subject/bifrost/mcp/bifrost-mcp-openapi-servers.md). STDIO servers can't use this auth type.

* A signed-in admin. Creating an AWS SigV4 server, or changing its signing settings, needs an admin signed in to Bifrost, since requests go out under Bifrost's own AWS identity. When dashboard authentication is off, declare the server in config.json instead.
