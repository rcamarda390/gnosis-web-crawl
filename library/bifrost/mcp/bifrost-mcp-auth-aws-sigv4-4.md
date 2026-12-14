---
title: "AWS SigV4: Troubleshooting"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/aws-sigv4.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS SigV4: Troubleshooting."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-aws-sigv4.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-aws-sigv4-3.md
---

# AWS SigV4

> Source: https://docs.getbifrost.ai/mcp/auth/aws-sigv4.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS SigV4: Troubleshooting.

## Troubleshooting

### "the MCP server refused the signed request"

The server checked the signature and refused it; AWS's reason follows in the message. The common causes:

* Not authorized to perform the action. The identity or role is missing the IAM permission in Choosing the service, or the policy's resource doesn't match the server.
* The credential scope is wrong. The region or service doesn't match the server. Check that the region is the one in the server's URL, and the service matches the table above.
* The signature has expired. The clock on Bifrost's host is more than five minutes off. Sync it with NTP.

### "could not get AWS credentials"

Bifrost couldn't obtain credentials. Without a role, check that the environment provides them: the Pod Identity association or IRSA annotation on the service account, the instance profile, or the environment variables. With a role, the message includes the reason AWS STS gave. Usually Bifrost's identity may not assume the role, or the external ID doesn't match the role's trust policy.

### "does not resolve to an AWS region"

The region is an env. or vault. reference whose value is missing or isn't a region. Set the variable or secret, then save again.

### A header "is set by the SigV4 signer"

A static header or an allowed extra header is Authorization or starts with X-Amz-. Remove it: the signature provides it.

## Next Steps

* [OpenAPI Servers](by-subject/bifrost/mcp/bifrost-mcp-openapi-servers.md) - Turn an API Gateway API into MCP tools, signed with AWS SigV4
* [OAuth Client Credentials](by-subject/bifrost/mcp/bifrost-mcp-auth-client-credentials.md) - Machine-to-machine servers that issue OAuth tokens instead
* [Connections, States & Lifecycles](by-subject/bifrost/mcp/bifrost-mcp-connections.md) - How shared clients connect and recover
