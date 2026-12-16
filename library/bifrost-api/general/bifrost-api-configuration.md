---
title: "Configuration"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Configuration."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-configuration-2.md
---

# Configuration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration.

Configuration management endpoints

Operations: 9.

## GET /api/config

Get configuration

Retrieves the current Bifrost configuration including client config, framework config,
auth config, and connection status for various stores.

Operation ID: getConfig. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/config: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| from_db | query | no | string | If true, fetch configuration directly from the database One of: true, false |

## GET /api/config: responses

Response 200: Successful response

Content type: application/json. Schema: GetConfigResponse
Configuration response

## GET /api/config: responses (cont. 1)

- client_config: object. Client configuration
  - drop_excess_requests: boolean. Whether to drop excess requests when rate limited
  - prometheus_labels: array of string. Custom Prometheus labels
  - allowed_origins: array of string. Allowed CORS origins
  - initial_pool_size: integer. Initial connection pool size
  - enable_logging: boolean. Whether logging is enabled
  - disable_content_logging: boolean. Whether content logging is disabled
  - object_storage_tags: object. Tags written on log objects in object storage, per log table. A table left out keeps its default tags; an empty list writes no tags. At most 10 tags per table. S3 stores them as object tags, Azure and GCS as metadata.
    - logs: array of one of: any, any
      - key: string, required. Tag key: letters, digits, spaces and + - = . _ : / @. Must not start with aws:, in any letter case, after leading spaces.
      - field: string. Log field the tag value is read from, such as provider, model or virtual_key_name. See object_storage_tag_catalog for each table's fields.
      - value: one of: one of: any, any, object, object. Static tag value: a literal, or "env.MY_VAR" to read it from the environment of each node. Vault references are not supported. A literal uses the same characters as a key and is at most 256 characters, counting a character outside the Basic Multilingual Plane twice as S3 does; an env reference has no length limit of its own. The object forms are how a saved value reads back: {"value", "type": "plain_text"} for a literal, {"value", "ref", "type": "env"} for a reference, whose value is empty or redacted.
    - mcp_logs: array of one of: any, any
      - key: string, required. Tag key: letters, digits, spaces and + - = . _ : / @. Must not start with aws:, in any letter case, after leading spaces.
      - field: string. Log field the tag value is read from, such as provider, model or virtual_key_name. See object_storage_tag_catalog for each table's fields.
