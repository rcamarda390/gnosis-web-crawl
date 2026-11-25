---
title: "Proxy Server: Reading Vertex errors"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: Reading Vertex errors."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-25.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-27.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: Reading Vertex errors.

## Reading Vertex errors

When Vertex rejects a request with 401, 403, 404 or 429, Headroom appends
a [headroom] hint: … note to error.message, sets an x-headroom-hint
response header, and logs a warning. The hint names the likely cause — expired
ADC, a partner model not yet enabled in Model Garden, or a model that is not
served in the requested location. Successful responses are never modified.

Hints are fixed text: they never echo your request path, project, credentials or
the underlying exception. With --backend vertex, a backend that cannot serve
(missing Vertex SDK, no ADC) returns the standard sanitized proxy error plus the
same kind of fixed hint; the raw provider detail is only in the proxy log, under
the response's request_id.

## Bedrock via a local gateway

--backend bedrock accepts Anthropic input (/v1/messages) and re-signs to AWS. Some setups are the other way around: the client already speaks Bedrock (e.g. Claude Code with CLAUDE_CODE_USE_BEDROCK=1, or any AWS SDK pointed at a custom endpoint), sending POST /model/{id}/invoke to a local gateway that re-signs and forwards to AWS (LiteLLM, LocalStack, a corporate Bedrock proxy).

--bedrock-api-url lets Headroom sit in that chain. It registers passthrough routes for /model/{id}/invoke and /model/{id}/invoke-with-response-stream, compresses the request body with the same pipeline as /v1/messages, and forwards to the gateway:

```bash
headroom proxy --bedrock-api-url http://127.0.0.1:4000
# then point the client's Bedrock endpoint at Headroom:
AWS_ENDPOINT_URL_BEDROCK_RUNTIME=http://127.0.0.1:8787 your-bedrock-client
```

The routes are registered only when --bedrock-api-url (or BEDROCK_TARGET_API_URL) is set — otherwise Bedrock requests fall through unchanged.

Note:

Rewriting the request body invalidates the caller's SigV4 signature (it covers a hash of the body). Point --bedrock-api-url at a gateway that re-signs or does not verify the inbound signature — never raw AWS, which would reject the request with 403. For direct-to-AWS compression, use --backend bedrock (which re-signs). The two are complementary.

## Environment variables

```bash
# For deliberate public access, configure the existing token and send it from callers.
export HEADROOM_HOST=0.0.0.0
export HEADROOM_PROXY_TOKEN='replace-with-a-secret'
export HEADROOM_PORT=8787
export HEADROOM_BUDGET=100.0

# Route OpenAI passthrough requests to a custom endpoint
export OPENAI_TARGET_API_URL=https://custom.openai.endpoint.com

# Route Anthropic passthrough requests to a custom endpoint
export ANTHROPIC_TARGET_API_URL=https://litellm.company.internal

# Compress Bedrock InvokeModel traffic, forwarding to a re-signing gateway
export BEDROCK_TARGET_API_URL=http://127.0.0.1:4000

headroom proxy
```
