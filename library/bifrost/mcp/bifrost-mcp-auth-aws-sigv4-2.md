---
title: "AWS SigV4: Choosing the service"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/aws-sigv4.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS SigV4: Choosing the service."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-aws-sigv4.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-aws-sigv4-3.md
---

# AWS SigV4

> Source: https://docs.getbifrost.ai/mcp/auth/aws-sigv4.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS SigV4: Choosing the service.

## Choosing the service

The service is the name the server's signature is checked against. It must match the AWS service at the URL you enter.

| Service | Server URL | IAM action | AWS docs |
| - | - | - | - |
| bedrock-agentcore (default) | An AgentCore Gateway: https://<gateway-id>.gateway.bedrock-agentcore.<region>.amazonaws.com/mcp | bedrock-agentcore:InvokeGateway | [Gateway inbound authorization](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway-inbound-auth.html) |
| aws-mcp | The AWS MCP Server: https://aws-mcp.<region>.api.aws/mcp | aws-mcp:InvokeMcp and the tools' own actions | [Setting up the AWS MCP Server](https://docs.aws.amazon.com/aws-mcp/latest/userguide/getting-started-aws-mcp-server.html) |
| lambda | A Lambda function URL with auth type AWS_IAM: https://<url-id>.lambda-url.<region>.on.aws/ | lambda:InvokeFunctionUrl and lambda:InvokeFunction | [Lambda function URL access](https://docs.aws.amazon.com/lambda/latest/dg/urls-auth.html) |
| execute-api | An API Gateway API with IAM authorization: https://<api-id>.execute-api.<region>.amazonaws.com/<stage>, usually as an [OpenAPI server](by-subject/bifrost/mcp/bifrost-mcp-openapi-servers.md) | execute-api:Invoke | [Control access for invoking an API](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-control-access-using-iam-policies-to-invoke-api.html) |

Bifrost signs only for these services, so a server entry can't sign requests to any other AWS API.

> [!WARNING]
>
> The AWS MCP Server's tools call other AWS APIs with the identity that signs the request. Scope Bifrost's identity or role to the actions those tools need, and limit which tools the server exposes.

## Setup

> [tab] Web UI
>
> 1. Go to MCP Registry and click New MCP Server.
> 2. Enter the server's name and URL, then choose AWS IAM (SigV4) as the Authentication type.
> 3. Under AWS SigV4 Signing, enter the Region, for example us-east-1 or us-gov-west-1.
> 4. Choose the Service. Keep bedrock-agentcore for an AgentCore Gateway.
> 5. To sign as a role in another account, enter its Role ARN. Then fill in External ID if the role's trust policy requires one, and Session name if you want a specific name in CloudTrail.
> 6. Click Create.
>
>    AWS SigV4 configuration in the New MCP Server form
>
> To change the signing settings later, open the server's Edit sheet and go to the Authentication tab.

> [tab] config.json
>
> An AgentCore Gateway, signed with Bifrost's own identity:
>
> ```json theme={null}
> {
>   "mcp": {
>     "client_configs": [
>       {
>         "name": "agentcore",
>         "connection_type": "http",
>         "connection_string": "https://my-gateway-id.gateway.bedrock-agentcore.us-east-1.amazonaws.com/mcp",
>         "auth_type": "aws_sigv4",
>         "tools_to_execute": ["*"],
>         "aws_sigv4": {
>           "region": "us-east-1"
>         }
>       }
>     ]
>   }
> }
> ```
>
> The same gateway in another account, through a role:
>
> ```json theme={null}
> {
>   "mcp": {
>     "client_configs": [
>       {
>         "name": "agentcore",
>         "connection_type": "http",
>         "connection_string": "https://my-gateway-id.gateway.bedrock-agentcore.us-gov-west-1.amazonaws.com/mcp",
>         "auth_type": "aws_sigv4",
>         "tools_to_execute": ["*"],
>         "aws_sigv4": {
>           "region": "us-gov-west-1",
>           "service": "bedrock-agentcore",
>           "role_arn": "arn:aws-us-gov:iam::123456789012:role/agentcore-invoke",
>           "external_id": "env.AGENTCORE_EXTERNAL_ID"
>         }
>       }
>     ]
>   }
> }
> ```
