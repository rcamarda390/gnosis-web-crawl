---
title: "Bifrost API overview"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#overview
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Bifrost API overview."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-overview-2.md
---

# Bifrost API overview

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#overview · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Bifrost API overview.

OpenAPI 3.1.0, API version 1.0.0.

Bifrost HTTP Transport API for AI model inference and gateway management.

This API provides a unified interface for interacting with multiple AI providers
including OpenAI, Anthropic, Bedrock, Gemini, and more through a single API,
along with comprehensive management APIs for configuring and monitoring the gateway.

API Structure

Unified Inference API (/v1/*)
The primary API using Bifrost's unified format. Model parameters use the format
provider/model (e.g., openai/gpt-4, anthropic/claude-3-opus).

Async Inference API (/v1/async/*)
Submit inference requests for asynchronous execution. Returns a job ID immediately
and allows polling for results. Supports all inference types except batches, files,
and containers.

Provider Integration APIs
Native provider-format APIs for drop-in compatibility:
- /openai/* - OpenAI-compatible API
- /anthropic/* - Anthropic-compatible API
- /genai/* - Google GenAI (Gemini) compatible API
- /bedrock/* - AWS Bedrock compatible API
- /cohere/* - Cohere compatible API

Framework Integration APIs
Multi-provider proxy endpoints for AI frameworks:
- /litellm/* - LiteLLM proxy with all provider formats
- /langchain/* - LangChain compatible endpoints
- /pydanticai/* - PydanticAI compatible endpoints

Management APIs (/api/*)
APIs for managing and monitoring the Bifrost gateway:
- /api/config - Configuration management
- /api/providers - Provider and API key management
- /api/plugins - Plugin management
- /api/governance/* - Virtual keys, teams, customers, budgets, rate limits, routing rules, and pricing overrides
- /api/logs - Log search and analytics
- /api/mcp/* - MCP (Model Context Protocol) client management
- /api/session/* - Authentication and session management
- /api/cache/* - Cache management
- /health - Health check endpoint

Fallbacks
Requests can include fallback models that will be tried if the primary model fails.

## Servers

- {baseUrl}: Your Bifrost instance

## AgentNotificationTokenAuth

Type: apiKey, header A2A-Notification-Token.

Gateway-minted per-configuration token for upstream push callbacks only.

## BearerAuth

Type: http, bearer.

Bearer token authentication. Use your provider API key or Bifrost authentication token.
Virtual keys (prefixed with sk-bf-) can also be passed here.

## ManagementBearerAuth

Type: http, bearer.

Management API authentication for /api/* endpoints. Use the Authorization header
with Bearer <token>, where <token> is one of:

- a Bifrost management API key,
- a dashboard session token issued by POST /api/session/login,
- base64 of <admin-username>:<admin-password> (legacy equivalent of BasicAuth).

Virtual keys (sk-bf-*) and the x-api-key header are not accepted on management APIs -
the sole exception is GET /api/governance/virtual-keys/quota, which is virtual-key-only.

Authentication alone is not sufficient in Bifrost Enterprise: each operation page shows a
Required Permissions table (Resource:Operation, for example Dashboard:View) above
its Authorizations section, and the caller's RBAC role or management API key scopes must
include what it lists, otherwise the request is rejected with 403 Forbidden.

A local admin — authenticated with the admin password, or any caller on a deployment with
dashboard auth disabled — bypasses these checks and can call every management endpoint.

OSS setup lock. On Bifrost OSS, while dashboard auth is not active (no admin account,
or auth disabled), every management endpoint except the public ones (/health,
/api/version, /api/session/is-auth-enabled, /api/session/login, ...) requires the
operator's setup token in the X-Bifrost-Setup-Token header, in place of Authorization.
The token is set with setup_token in config.json or the BIFROST_SETUP_TOKEN
environment variable. A missing header returns 401, a wrong token 403. The header
stops working once dashboard auth is enabled. The dashboard instead trades the token once
for an HttpOnly bifrost_setup_session cookie via POST /api/session/setup.
See [Required permissions](by-subject/bifrost/api/bifrost-api-procuring-api-keys.md) for how
permissions are derived and which endpoints are exempt.
