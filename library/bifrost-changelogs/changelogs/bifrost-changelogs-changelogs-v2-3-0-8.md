---
title: "v2.3.0: ✨ Features (cont. 13)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: ✨ Features (cont. 13)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-7.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-9.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: ✨ Features (cont. 13).

## ✨ Features (cont. 13)

* Access Profiles for Teams, Business Units and Customers - *(enterprise)* A team, business unit or customer can hold an access profile instead of its own budgets and rate limit, and every virtual key under it is governed by that profile. Virtual keys can now be owned by a business unit (business_unit_id), and a business unit holds at most one budget. config.json accepts access_profile on governance.teams, governance.customers and governance.business_units, roles accept the new business-unit-data and customer-data data access scopes, and the dashboard hides a key's own limit editors when a profile governs it
* Per-Virtual-Key Content Logging Control - Virtual keys have a tri-state disable_content_logging: omitted or null inherits client.disable_content_logging, true keeps that key's request and response content out of the log store and strips it from OpenTelemetry export (MCP arguments included), false keeps content in the log store even when the client setting turns it off. The per-request x-bf-disable-content-logging header still wins. The virtual key editor has an Inherit / Off / On select, and the CLI has --disable-content-logging
* Auto-Delete Expired Virtual Keys - Virtual keys can set delete_after_expire (requires expires_at, 400 otherwise). A daily job deletes flagged keys once they expire and posts one notification with the counts. The expiry picker has a matching option

## ✨ Features (cont. 14)

* Global Proxy in config.json and for All Outbound Traffic - The global outbound proxy can be declared as a top-level proxy_config in config.json (enabled, url, username, password, no_proxy, timeout, skip_tls_verify, enable_for_scim, enable_for_inference, enable_for_api) and in Helm. With enable_for_api on, MCP connections, MCP OAuth discovery, model catalog sync, OpenTelemetry export, webhooks, skill fetches and plugin downloads go through it, each keeping its own SSRF policy. With enable_for_inference on, providers without their own proxy_config now actually send inference through it (the flag was stored but never read before), and multi-entry no_proxy lists match on both fasthttp and net/http paths
* Adaptive Routing Incidents and Attempt Metadata - *(enterprise)* Adaptive Routing has an Incidents page in the sidebar. Load balancer decisions for each attempt are written to log metadata under the reserved bifrost_alb_ prefix (caller headers cannot spoof them) and hidden from the log filter sidebar and metadata grid. Docs cover held keys, incidents and the /api/adaptive-routing endpoints
* Governance Dashboard Updates - *(enterprise UI)* New Org Chart page under Governance and an enterprise Home landing page; Business Units navigation checks its own BusinessUnits permission; new BackgroundJobs RBAC resource; Warp follows RBAC; create, edit, delete and rotate controls follow the viewer's permissions with a tooltip explaining why they are disabled; the customers list shows a server-side team count
* SSO and SCIM Updates - Every SSO provider's SCIM block accepts attributeProjectMappings (add users to existing projects when an IdP attribute matches a value or glob; memberships granted by a rule are revoked when it stops matching) and bulkSyncInterval (directory reconcile interval, default 24h, from 1h to 30d), in config.json and Helm. The generic SSO provider accepts a login displayName, and a new identity sync guide aligns the IdP setup docs
