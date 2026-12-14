---
title: "Audit Logs: Event names and diffs"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Audit Logs: Event names and diffs."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-2.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-4.md
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Audit Logs: Event names and diffs.

## Event names and diffs

Bifrost records each management change as a named event and stores a diff of the fields that changed:

```json theme={null}
{
  "eventName": "virtual_key.updated",
  "severity": "info",
  "changes": {
    "fields": [
      { "path": "budget.max_limit", "old": 100, "new": 250 },
      { "path": "keys[0].value", "redacted": true }
    ]
  }
}
```

Every named event, with what it means and when it occurs, is listed in the event reference.

Sign-in routes are named whether they succeed or fail: auth.login (password and SSO), auth.logout, auth.session_refreshed, auth.setup_session_started, and auth.agent_token_issued, auth.agent_token_refreshed and auth.agent_logout for the edge agent. A sign-in that also provisions a new user writes both rows.

Changes your identity provider pushes over SCIM are recorded as system events (scim.user_created, scim.user_updated, scim.user_deactivated, scim.user_deleted and the matching scim.group_* events) with initiator system:scim.

A request that has no named event still gets a name derived from the route. A write below an entity is named after the sub-route with action update, so it never reads as the entity itself being deleted. Route-derived names are not listed in the event reference.

POST routes that only test or preview something are recorded with action read, so a dry run never reads as a change. POST /api/cluster/diagnostic reads cluster.diagnostic_run, and webhook tests, previews, verify and discovery calls read .tested, .previewed, .verified and .config_discovered (or .endpoints_discovered, .claims_discovered). Relay usage previews and OpenAPI spec fetches read relay.usage_previewed and relay.openapi_spec_fetched, model router classifications and suggestion impact previews read model_router.classified and model_router.impact_previewed, and starting a provider sign-in reads provider.sign_in_started. The sign-in's device code polling is not recorded.

## Event names and diffs (cont. 1)

Derived names use the entity a route acts on: DELETE /api/warp/conversations/{id} reads warp_conversation.deleted, routes under /api/routing/model-routers/{id} read model_router.*, and routes under /api/scim/providers/{name} read identity_provider.* with the provider as target. A Warp chat message reads warp_conversation.message_sent.

Role assignment, role permission changes, API key creation and updates, identity provider changes, license uploads, SCIM provisioning token rotation, trusted network changes, Edge app approvals and changes to the Edge legacy CA key cutoff are recorded at severity high.

Diffs leave out secret values. A field whose name looks like a secret shows up with redacted: true and no values. That covers value, key, secret, token, password, api_key, client_secret, private_key, authorization, cookie, credential, credentials, and any name ending in _key, _secret, _token or _password. Provider configs, provider keys, MCP clients, identity providers and guardrail configs are diffed from their redacted forms. URLs have their credentials and query values masked, but not their path. So one gap remains: a secret embedded in a URL path, such as a Slack incoming webhook or an MCP library entry's connection URL, shows up in the diff, the same way it shows up in the API response. Fields that change on every write without anyone choosing to change them are left out: created_at, updated_at, usage counters, reset times, config hashes, and the row IDs and owner keys of nested records. Adding a budget to a virtual key reports its limit and reset window, not a dozen bookkeeping fields. A diff stops at 200 fields or 16 KB and sets truncated: true.
