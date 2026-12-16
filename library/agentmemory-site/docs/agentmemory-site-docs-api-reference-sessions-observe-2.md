---
title: "Record an observation: OpenAPI"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/api-reference/sessions/observe.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Record an observation: OpenAPI."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-api-reference-sessions-observe.md
---

# Record an observation

> Source: https://www.agent-memory.dev/docs/api-reference/sessions/observe.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Record an observation: OpenAPI.

## OpenAPI

````yaml POST /agentmemory/observe
openapi: 3.1.0
info:
  title: agentmemory REST API
  version: 0.9.36
  summary: Local REST API of the agentmemory server.
  description: >-
    agentmemory is self-hosted. This API is served by the agentmemory server you
    run on your own machine (`npx -y @agentmemory/agentmemory@latest`), on
    127.0.0.1:3111 by default. agent-memory.dev does not host it. Change the
    port with `--port` or `III_REST_PORT`. Writes that carry a body must send
    `Content-Type: application/json`. This document is generated from the route
    registrations in the agentmemory source; field lists come from what each
    handler reads, and the server validates every request.
  license:
    name: Apache-2.0
    identifier: Apache-2.0
servers:
  - url: http://localhost:3111
    description: Your local agentmemory server (self-hosted, default port)
security:
  - bearerAuth: []
tags:
  - name: actions
    description: Endpoints under /agentmemory/actions
  - name: audit
    description: Endpoints under /agentmemory/audit
  - name: auto-forget
    description: Endpoints under /agentmemory/auto-forget
  - name: branch
    description: Endpoints under /agentmemory/branch
  - name: capture
    description: Endpoints under /agentmemory/capture
  - name: cascade-update
    description: Endpoints under /agentmemory/cascade-update
  - name: checkpoints
    description: Endpoints under /agentmemory/checkpoints
  - name: claude-bridge
    description: Endpoints under /agentmemory/claude-bridge
  - name: commits
    description: Endpoints under /agentmemory/commits
  - name: compress-file
    description: Endpoints under /agentmemory/compress-file
  - name: compression
    description: Endpoints under /agentmemory/compression
  - name: config
    description: Endpoints under /agentmemory/config
  - name: consolidate
    description: Endpoints under /agentmemory/consolidate
  - name: consolidate-pipeline
    description: Endpoints under /agentmemory/consolidate-pipeline
  - name: consolidation
    description: Endpoints under /agentmemory/consolidation
  - name: context
    description: Endpoints under /agentmemory/context
  - name: counts
    description: Endpoints under /agentmemory/counts
  - name: crystals
    description: Endpoints under /agentmemory/crystals
  - name: diagnostics
    description: Endpoints under /agentmemory/diagnostics
  - name: enrich
    description: Endpoints under /agentmemory/enrich
  - name: evict
    description: Endpoints under /agentmemory/evict
  - name: evolve
    description: Endpoints under /agentmemory/evolve
  - name: export
    description: Endpoints under /agentmemory/export
  - name: facets
    description: Endpoints under /agentmemory/facets
  - name: file-context
    description: Endpoints under /agentmemory/file-context
  - name: flow
    description: Endpoints under /agentmemory/flow
  - name: forget
    description: Endpoints under /agentmemory/forget
  - name: frontier
    description: Endpoints under /agentmemory/frontier
  - name: generate-rules
    description: Endpoints under /agentmemory/generate-rules
  - name: governance
    description: Endpoints under /agentmemory/governance
  - name: graph
    description: Endpoints under /agentmemory/graph
  - name: health
    description: Endpoints under /agentmemory/health
  - name: import
    description: Endpoints under /agentmemory/import
  - name: insights
    description: Endpoints under /agentmemory/insights
  - name: leases
    description: Endpoints under /agentmemory/leases
  - name: lessons
    description: Endpoints under /agentmemory/lessons
  - name: livez
    description: Endpoints under /agentmemory/livez
  - name: mcp
    description: Endpoints under /agentmemory/mcp
  - name: memories
    description: Endpoints under /agentmemory/memories
  - name: mesh
    description: Endpoints under /agentmemory/mesh
  - name: metrics
    description: Endpoints under /agentmemory/metrics
  - name: migrate
    description: Endpoints under /agentmemory/migrate
  - name: next
    description: Endpoints under /agentmemory/next
  - name: observations
    description: Endpoints under /agentmemory/observations
  - name: observe
    description: Endpoints under /agentmemory/observe
  - name: obsidian
    description: Endpoints under /agentmemory/obsidian
  - name: patterns
    description: Endpoints under /agentmemory/patterns
  - name: procedural
    description: Endpoints under /agentmemory/procedural
  - name: profile
    description: Endpoints under /agentmemory/profile
  - name: reflect
    description: Endpoints under /agentmemory/reflect
  - name: relations
    description: Endpoints under /agentmemory/relations
  - name: remember
    description: Endpoints under /agentmemory/remember
  - name: replay
    description: Endpoints under /agentmemory/replay
  - name: routines
    description: Endpoints under /agentmemory/routines
  - name: search
    description: Endpoints under /agentmemory/search
  - name: semantic
    description: Endpoints under /agentmemory/semantic
  - name: sentinels
    description: Endpoints under /agentmemory/sentinels
  - name: session
    description: Endpoints under /agentmemory/session
  - name: sessions
    description: Endpoints under /agentmemory/sessions
  - name: signals
    description: Endpoints under /agentmemory/signals
  - name: sketches
    description: Endpoints under /agentmemory/sketches
  - name: slot
    description: Endpoints under /agentmemory/slot
  - name: slots
    description: Endpoints under /agentmemory/slots
  - name: smart-search
    description: Endpoints under /agentmemory/smart-search
  - name: snapshot
    description: Endpoints under /agentmemory/snapshot
  - name: snapshots
    description: Endpoints under /agentmemory/snapshots
  - name: status
    description: Endpoints under /agentmemory/status
  - name: summarize
    description: Endpoints under /agentmemory/summarize
  - name: team
    description: Endpoints under /agentmemory/team
  - name: timeline
    description: Endpoints under /agentmemory/timeline
  - name: verify
    description: Endpoints under /agentmemory/verify
  - name: viewer
    description: Endpoints under /agentmemory/viewer
  - name: vision-embed
    description: Endpoints under /agentmemory/vision-embed
  - name: vision-search
    description: Endpoints under /agentmemory/vision-search
  - name: workspace
    description: Endpoints under /agentmemory/workspace
externalDocs:
  description: README API section
  url: https://github.com/rohitg00/agentmemory#api
paths:
  /agentmemory/observe:
    post:
      tags:
        - observe
      summary: Capture observation
      description: >-
        Capture observation. Handled by the iii function `api::observe`, which
        calls `mem::capture`. Requires the bearer secret.
      operationId: postObserve
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                cwd:
                  type: string
                data: {}
                eventId:
                  type: string
                hookType:
                  type: string
                project:
                  type: string
                sessionId:
                  type: string
                timestamp:
                  type: string
              required:
                - cwd
                - hookType
                - project
                - sessionId
                - timestamp
              additionalProperties: true
      responses:
        '200':
          description: OK
          content:
            application/json:
              schema:
                description: >-
                  JSON result. Its shape follows the function the endpoint
                  calls.
        '201':
          description: Created
          content:
            application/json:
              schema:
                description: >-
                  JSON result. Its shape follows the function the endpoint
                  calls.
        '202':
          description: Accepted
          content:
            application/json:
              schema:
                description: >-
                  JSON result. Its shape follows the function the endpoint
                  calls.
        '400':
          description: Invalid request
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Error'
        '401':
          description: Missing or wrong bearer token
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Error'
        '403':
          description: Origin not allowed, or forbidden
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Error'
        '415':
          description: Content-Type must be application/json
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Error'
        '422':
          description: Unprocessable
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Error'
        '503':
          description: Unavailable or feature disabled
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Error'
components:
  schemas:
    Error:
      type: object
      description: >-
        Error body. Validation, auth and availability errors return {"error":
        string}. Feature-flag errors add flag, enableHow and docsHref. Some
        failures return the underlying function result with success: false.
      properties:
        error:
          type: string
        success:
          type: boolean
        flag:
          type: string
        enableHow:
          type: string
        docsHref:
          type: string
      additionalProperties: true
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
      description: >-
        The value of AGENTMEMORY_SECRET. When it is unset, the server generates
        a secret into ~/.agentmemory/secret on first start.

````
