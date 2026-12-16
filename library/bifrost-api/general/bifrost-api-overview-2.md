---
title: "Bifrost API overview: BasicAuth"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#overview
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Bifrost API overview: BasicAuth."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-overview.md
  - by-subject/bifrost-api/general/bifrost-api-overview-3.md
---

# Bifrost API overview

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#overview · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Bifrost API overview: BasicAuth.

## BasicAuth

Type: http, basic.

Basic authentication using the Bifrost admin username and password
(auth_config.admin_username / auth_config.admin_password).
Accepted on management APIs (/api/*, /metrics, /ws) only - the inference
middleware never validates Basic credentials.

## VirtualKeyAuth

Type: apiKey, header x-bf-vk.

Bifrost Virtual Key for governance, routing, and access control. Supported on all inference endpoints (/v1/*, /openai/*, /anthropic/*, /bedrock/*, /cohere/*, /genai/*, /langchain/*, /litellm/*, /pydanticai/*, /mcp), not on management APIs (/api/*) - with the single
exception of the self-service GET /api/governance/virtual-keys/quota, where the virtual key is the credential.
Example: sk-bf-* prefixed keys.

## ApiKeyAuth

Type: apiKey, header x-api-key.

API key authentication via the x-api-key header.
Virtual keys (prefixed with sk-bf-) can also be passed here.

## VirtualKeyBearerAuth

Type: http, bearer.

Virtual key passed as a bearer token. The value MUST be an sk-bf- prefixed Bifrost
virtual key - provider API keys and Bifrost management/session tokens are not accepted
on endpoints that use this scheme.

## VirtualKeyApiKeyAuth

Type: apiKey, header x-api-key.

Virtual key passed via the x-api-key header. The value MUST be sk-bf- prefixed;
provider API keys are not accepted on endpoints that use this scheme.

## VirtualKeyGoogleAuth

Type: apiKey, header x-goog-api-key.

Virtual key passed via the Google GenAI x-goog-api-key header. The value MUST be
sk-bf- prefixed.

## VirtualKeyAzureAuth

Type: apiKey, header api-key.

Virtual key passed via the Azure-style api-key header. The value MUST be
sk-bf- prefixed.

## SessionCookieAuth

Type: apiKey, cookie token.

Dashboard session authentication via the HTTPOnly token cookie that is
set by POST /api/session/login. Used by the Bifrost UI for same-origin
requests in place of an Authorization header, and honoured as a fallback
on every /api/* management route when no Authorization header is sent.
It is listed explicitly only on the endpoints where a non-browser client
realistically uses it (/api/session/logout, /api/session/ws-ticket, /ws);
elsewhere prefer ManagementBearerAuth.

## Error response schemas

4xx and 5xx responses on the tag pages name one of these schemas.

## A2AJSONRPCError

- jsonrpc: string, required. Value: "2.0"
- id: string or number or null, required
- error: object, required
  - code: integer, required
  - message: string, required
  - data: array of object

## A2ARESTError

- error: object, required
  - code: integer, required
  - status: string, required
  - message: string, required
  - details: array of object

## BedrockError

- message: string
- type: string
