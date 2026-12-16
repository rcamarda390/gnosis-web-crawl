---
title: "Configuration: PUT /api/config"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Configuration: PUT /api/config."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-configuration.md
  - by-subject/bifrost-api/general/bifrost-api-configuration-8.md
  - by-subject/bifrost-api/general/bifrost-api-configuration-10.md
---

# Configuration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration: PUT /api/config.

## PUT /api/config

Update configuration

Updates the Bifrost configuration. Supports hot-reloading of certain settings
like drop_excess_requests. Some settings may require a restart to take effect.
Creating the very first admin account requires auth_config.setup_token. When an
admin account already exists but dashboard authentication is disabled, a request
that re-enables it or changes admin_username / admin_password must carry either
auth_config.current_password (the stored admin password) or a valid
auth_config.setup_token; otherwise it is refused with 403. A genuinely
authenticated session needs neither. Changing
client_config.mcp_oauth_private_allowlist also requires an authenticated
admin session and is refused with 403 while dashboard authentication is off.

Operation ID: updateConfig. Auth: ManagementBearerAuth or BasicAuth.

## PUT /api/config: request body

Required: yes.

Content type: application/json. Schema: UpdateConfigRequest
Update configuration request

## PUT /api/config: request body (cont. 1)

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
