---
title: "Agent Gateway: POST /agents/a2a/{name}/json-rpc: request body (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Agent Gateway: POST /agents/a2a/{name}/json-rpc: request body (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-3.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent Gateway: POST /agents/a2a/{name}/json-rpc: request body (cont. 1).

## POST /agents/a2a/{name}/json-rpc: request body (cont. 1)

- variant 1: object
  - jsonrpc: string, required. Value: "2.0"
  - id: string or number, required
  - method: string, required. Value: "SendMessage"
  - params: A2ASendMessageRequest, required
    - tenant: string
    - configuration: A2ASendMessageConfig
      - acceptedOutputModes: array of string
      - returnImmediately: boolean
      - historyLength: integer
      - taskPushNotificationConfig: A2APushConfig
    - message: A2AMessage, required
      - messageId: string, required
      - contextId: string
      - extensions: array of string
      - metadata: object, map of string to any
      - parts: array of A2APart, required
      - referenceTaskIds: array of string
      - role: string, required. One of: ROLE_USER, ROLE_AGENT, ROLE_UNSPECIFIED
      - taskId: string
    - metadata: object, map of string to any
- variant 2: object
  - jsonrpc: string, required. Value: "2.0"
  - id: string or number, required
  - method: string, required. Value: "SendStreamingMessage"
  - params: A2ASendMessageRequest, required
    - (fields of A2ASendMessageRequest listed above)
- variant 3: object
  - jsonrpc: string, required. Value: "2.0"
  - id: string or number, required
  - method: string, required. Value: "GetTask"
  - params: A2AGetTaskRequest, required
    - tenant: string
    - id: string, required
    - historyLength: integer
- variant 4: object
  - jsonrpc: string, required. Value: "2.0"
  - id: string or number, required
  - method: string, required. Value: "ListTasks"
  - params: A2AListTasksRequest, required
    - tenant: string
    - contextId: string
    - status: string
    - pageSize: integer
    - pageToken: string
    - historyLength: integer
    - statusTimestampAfter: string (date-time)
    - includeArtifacts: boolean
- variant 5: object
  - jsonrpc: string, required. Value: "2.0"
  - id: string or number, required
  - method: string, required. Value: "CancelTask"
  - params: A2ACancelTaskRequest, required
    - tenant: string

## POST /agents/a2a/{name}/json-rpc: request body (cont. 2)

    - id: string, required
    - metadata: object, map of string to any
- variant 6: object
  - jsonrpc: string, required. Value: "2.0"
  - id: string or number, required
  - method: string, required. Value: "SubscribeToTask"
  - params: A2ASubscribeToTaskRequest, required
    - tenant: string
    - id: string, required
- variant 7: object
  - jsonrpc: string, required. Value: "2.0"
  - id: string or number, required
  - method: string, required. Value: "GetExtendedAgentCard"
  - params: A2AGetExtendedAgentCardRequest, required
    - tenant: string
- variant 8: object
  - jsonrpc: string, required. Value: "2.0"
  - id: string or number, required
  - method: string, required. Value: "CreateTaskPushNotificationConfig"
  - params: A2APushConfig, required
    - tenant: string
    - taskId: string, required
    - id: string
    - authentication: A2APushAuthInfo
      - credentials: string
      - scheme: string, required
    - token: string
    - url: string, required
- variant 9: object
  - jsonrpc: string, required. Value: "2.0"
  - id: string or number, required
  - method: string, required. Value: "GetTaskPushNotificationConfig"
  - params: A2AGetTaskPushConfigRequest, required
    - tenant: string
    - taskId: string, required
    - id: string, required
- variant 10: object
  - jsonrpc: string, required. Value: "2.0"
  - id: string or number, required
  - method: string, required. Value: "ListTaskPushNotificationConfigs"
  - params: A2AListTaskPushConfigRequest, required
    - tenant: string
    - taskId: string, required
    - pageSize: integer
    - pageToken: string
- variant 11: object
  - jsonrpc: string, required. Value: "2.0"
  - id: string or number, required
  - method: string, required. Value: "DeleteTaskPushNotificationConfig"
  - params: A2ADeleteTaskPushConfigRequest, required
    - tenant: string
    - taskId: string, required
    - id: string, required

Example:
