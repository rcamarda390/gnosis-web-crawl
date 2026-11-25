---
title: "Passthrough: Bedrock Passthrough"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/passthrough.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Passthrough: Bedrock Passthrough."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-passthrough.md
  - by-subject/bifrost/integrations/bifrost-integrations-passthrough-3.md
---

# Passthrough

> Source: https://docs.getbifrost.ai/integrations/passthrough.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Passthrough: Bedrock Passthrough.

## Bedrock Passthrough

* Uses bedrock as the default provider.

* Not a general AWS proxy. Bifrost forwards only the Bedrock operations it has no native route for, and refuses every other path, method or malformed identifier with a 400 before any request is built:

  | Operation | Method and path (after /bedrock_passthrough) | AWS service host |
  | - | - | - |
  | InvokeAgent | POST /agents/{agentId}/agentAliases/{agentAliasId}/sessions/{sessionId}/text | bedrock-agent-runtime |
  | Retrieve (knowledge base) | POST /knowledgebases/{knowledgeBaseId}/retrieve | bedrock-agent-runtime |
  | ApplyGuardrail | POST /guardrail/{guardrailId}/version/{version}/apply | bedrock-runtime |

* Identifiers follow the character sets AWS documents for each parameter: agent, alias, knowledge-base and guardrail ids are alphanumeric, a session id may also contain ., _, : and - (but never consists only of dots), and a guardrail version is DRAFT or a number from 1 to 8 digits. An ARN is not accepted in place of an id.

* The host comes from the key's region (or its endpoints overrides). Credentials in the incoming request are never forwarded. InvokeAgent and Retrieve are always signed with the key's AWS credentials (SigV4, service bedrock), because AWS does not accept Bedrock API keys for Agents Runtime operations: a key that holds only an API key is refused with a 400 for those two operations, so select a key that has an access key and secret key or a role (for example with x-bf-api-key). ApplyGuardrail sends the key's Bedrock API key as a bearer token when it has one, and is SigV4-signed otherwise.

## Bedrock Passthrough (cont. 1)

* The AWS status and body come back unchanged, together with the response headers Bifrost forwards, including Content-Type and X-Amzn-* such as X-Amzn-Errortype and X-Amzn-Requestid. Transport-level headers (for example Content-Length, Content-Encoding, Transfer-Encoding, Connection and Date) and credential-bearing ones (Set-Cookie, anything that looks like an API key or secret, and X-Amzn-Oidc-*) are removed, so an upstream ResourceNotFoundException still reaches the caller with its exception type. InvokeAgent is forwarded to the client as AWS produces it, so a long agent run is not buffered and is not bound by the gateway's whole-response timeout (only a stalled connection ends it, via the stream idle timeout). Retrieve and ApplyGuardrail are returned as a single response.
