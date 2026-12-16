---
title: "Agent Gateway: POST /agents/a2a/{name}/json-rpc: request body (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Agent Gateway: POST /agents/a2a/{name}/json-rpc: request body (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-2.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-4.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent Gateway: POST /agents/a2a/{name}/json-rpc: request body (cont. 3).

## POST /agents/a2a/{name}/json-rpc: request body (cont. 3)

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "SendMessage",
  "params": {
    "message": {
      "messageId": "message-1",
      "role": "ROLE_USER",
      "parts": [
        {
          "text": "Hello"
        }
      ]
    }
  }
}
```

## POST /agents/a2a/{name}/json-rpc: responses

Response 200: Success

Content type: application/json. Schema: A2AJSONRPCResponse

## POST /agents/a2a/{name}/json-rpc: responses (cont. 1)

- variant 1: A2AJSONRPCError
  - jsonrpc: string, required. Value: "2.0"
  - id: string or number or null, required
  - error: object, required
    - code: integer, required
    - message: string, required
    - data: array of object
- variant 2: object
  - jsonrpc: string, required. Value: "2.0"
  - id: string or number or null, required
  - result: one of: A2ATask, A2AListTasksResponse, A2AAgentCard, A2APushConfig, A2AListTaskPushConfigResponse, null, A2AEvent
    - variant 1: A2ATask
      - id: string, required
      - artifacts: array of A2AArtifact
      - contextId: string, required
      - history: array of A2AMessage
      - metadata: object, map of string to any
      - status: A2ATaskStatus, required
    - variant 2: A2AListTasksResponse
      - tasks: array of A2ATask, required
      - totalSize: integer, required
      - pageSize: integer, required
      - nextPageToken: string, required
    - variant 3: A2AAgentCard
      - supportedInterfaces: array of A2AAgentInterface, required
      - capabilities: A2AAgentCapabilities, required
      - defaultInputModes: array of string, required
      - defaultOutputModes: array of string, required
      - description: string, required
      - documentationUrl: string
      - iconUrl: string
      - name: string, required
      - provider: A2AAgentProvider
      - securityRequirements: array of object
      - securitySchemes: object, map of string to object
      - signatures: array of A2AAgentCardSignature
      - skills: array of A2AAgentSkill, required
      - version: string, required
    - variant 4: A2APushConfig
      - (fields of A2APushConfig listed above)
    - variant 5: A2AListTaskPushConfigResponse
      - configs: array of A2APushConfig, required
      - nextPageToken: string
    - variant 7: A2AEvent
      - message: A2AMessage
      - task: A2ATask
      - statusUpdate: A2ATaskStatusUpdateEvent
      - artifactUpdate: A2ATaskArtifactUpdateEvent
Content type: text/event-stream. Schema: string

## POST /agents/a2a/{name}/json-rpc: responses (cont. 2)

Response 401: Authentication required. Error code -31401.. Schema: A2AJSONRPCError

Response 404: Unknown or disabled agent; empty body.

## POST /agents/a2a/{name}/push/callback

Receive upstream push notification

Upstream-only callback. Present the per-configuration token minted by Bifrost in A2A-Notification-Token. Bifrost verifies the event and task, then queues delivery to the registered downstream callback. Retransmissions are deduplicated. A downstream virtual key does not authenticate this endpoint.

Operation ID: agent_push_callback_post. Auth: AgentNotificationTokenAuth.

## POST /agents/a2a/{name}/push/callback: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| name | path | yes | string |  |
