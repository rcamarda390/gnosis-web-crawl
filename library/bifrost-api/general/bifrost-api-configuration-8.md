---
title: "Configuration: GET /api/config: responses (cont. 14)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Configuration: GET /api/config: responses (cont. 14)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-configuration.md
  - by-subject/bifrost-api/general/bifrost-api-configuration-7.md
  - by-subject/bifrost-api/general/bifrost-api-configuration-9.md
---

# Configuration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration: GET /api/config: responses (cont. 14).

## GET /api/config: responses (cont. 14)

  - openapi_url: string. OpenAPI spec /v1/mcp builds its tools from: an http(s) URL, or a path relative to the app directory (for air-gapped installs). Empty reads the default spec, https://getbifrost.ai/openapi-oss.json. Saving a new value rebuilds /v1/mcp from it. If the new spec cannot be loaded, the previous tools stay in service and the new spec is tried again on a later settings save or on restart. A save that also turns off client_config.bifrost_mcp_allow_writes or clears client_config.bifrost_url never leaves the previous, broader tools in service: /v1/mcp either serves within the new settings or answers 503 and retries in the background. Omit the field to keep the stored value.
- auth_config: object. Absent when no admin account has been configured yet (first-time setup). Once an admin account exists, this is always present. Available starting in Bifrost 2.0.0-prerelease3; earlier versions always returned this field.
  - admin_username: string
  - admin_password: string. Password (redacted as <redacted> in responses)
  - is_enabled: boolean
  - disable_auth_on_inference: boolean. Deprecated and ignored. Use client_config.enforce_auth_on_inference instead.. Deprecated
- skills_marketplace_base_url: string. Resolved public Skills Repository marketplace base URL. Empty when the URL is unset.
- is_git_available: boolean. Whether Git is available on the Bifrost server for marketplace serving.
- is_db_connected: boolean
- is_cache_connected: boolean
- is_logs_connected: boolean
- is_object_storage_connected: boolean. Whether the logs store offloads payloads to object storage.
- object_storage_tag_catalog: object, map of string to object. Per log table, the fields an object storage tag can read and the default tags.
  - fields: array of object
    - name: string
    - enterprise: boolean. The field is only populated on Bifrost Enterprise.
  - defaults: array of one of: any, any

## GET /api/config: responses (cont. 15)

    - key: string, required. Tag key: letters, digits, spaces and + - = . _ : / @. Must not start with aws:, in any letter case, after leading spaces.
    - field: string. Log field the tag value is read from, such as provider, model or virtual_key_name. See object_storage_tag_catalog for each table's fields.
    - value: one of: one of: any, any, object, object. Static tag value: a literal, or "env.MY_VAR" to read it from the environment of each node. Vault references are not supported. A literal uses the same characters as a key and is at most 256 characters, counting a character outside the Basic Multilingual Plane twice as S3 does; an env reference has no length limit of its own. The object forms are how a saved value reads back: {"value", "type": "plain_text"} for a literal, {"value", "ref", "type": "env"} for a reference, whose value is empty or redacted.
      - variant 2: object. A literal.
      - variant 3: object. An environment reference.
- proxy_config: object. Global proxy configuration
  - enabled: boolean
  - type: string. One of: http, socks5, tcp
  - url: string. Proxy URL (http or https). Private and loopback hosts are accepted; link-local and unspecified addresses are rejected.
  - username: string
  - password: string. Password (redacted as <redacted> in responses)
  - no_proxy: string
  - timeout: integer
  - skip_tls_verify: boolean
  - enable_for_scim: boolean
  - enable_for_inference: boolean
  - enable_for_api: boolean
- restart_required: object. Restart required configuration
  - required: boolean
  - reason: string

Response 500: Internal server error. Schema: BifrostError
