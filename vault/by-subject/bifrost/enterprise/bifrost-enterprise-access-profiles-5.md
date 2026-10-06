---
title: "Access Profiles: Configure MCP tool access"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/access-profiles.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Access Profiles: Configure MCP tool access."
relates_to: ["bifrost-enterprise-access-profiles", "bifrost-enterprise-access-profiles-4", "bifrost-enterprise-access-profiles-6"]
---

# Access Profiles

> Source: https://docs.getbifrost.ai/enterprise/access-profiles.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Access Profiles: Configure MCP tool access.

## Configure MCP tool access

<Frame>
  <img src="https://mintcdn.com/bifrost/QLFHHuNxpXu9WNnT/media/access-profiles/access-profile-mcp-config.png?fit=max&auto=format&n=QLFHHuNxpXu9WNnT&q=85&s=8542a9cd34982cc5f38efb46e7c235a2" alt="Access Profiles MCP configuration" width="1664" height="2298" data-path="media/access-profiles/access-profile-mcp-config.png" />
</Frame>

* **Virtual MCPs** - Multi-select existing [Virtual MCPs](/enterprise/virtual-mcps) to grant. Selected vMCPs appear as removable badges.
* **MCP Servers** - Multi-select MCP servers. Granting a server means "all tools from this server".
* **Individual Tool Overrides** - Add specific tools with either `include` or `exclude` action. Use this for surgical adjustments that the group + server selection does not express.

<Warning>
  If you grant a whole MCP server (allow-all on that client) and then add an `exclude` override targeting the same client, the form shows a
  conflict alert and saving is rejected. A virtual key can only carry positive allowlists per client; "all minus X" cannot be represented.
</Warning>

## Save and assign

Click **Create**. To make the profile take effect for users, attach it to one or more roles from the Roles page, attach it to a user directly from their User Detail Sheet, or map it from an IdP attribute (see [Attribute mappings](/enterprise/user-provisioning#attribute-mappings)). A user can hold profiles from all three sources at once.

<Frame>
  <img src="https://mintcdn.com/bifrost/QLFHHuNxpXu9WNnT/media/access-profiles/access-profile-rbac.png?fit=max&auto=format&n=QLFHHuNxpXu9WNnT&q=85&s=7b944763d0a6fcc27186f8082554c922" alt="Access Profiles RBAC level attachment" width="2970" height="2238" data-path="media/access-profiles/access-profile-rbac.png" />
</Frame>

For each attachment you can:

* **Set as default for new users** - Auto-assign the profile when users gain this role.
* **Apply to existing users with this role** - Provision the profile to everyone who already holds the role.

## Propagate changes

When you edit an existing profile, the action bar shows **Save** (template-only edit) and **Save and Propagate** (template edit plus immediate propagation to all user copies). The propagate dialog lets you choose exactly which fields to push:

<Frame>
  <img src="https://mintcdn.com/bifrost/QLFHHuNxpXu9WNnT/media/access-profiles/access-profiles-save-and-propagate.png?fit=max&auto=format&n=QLFHHuNxpXu9WNnT&q=85&s=cf52580834aea7b321ba202f1588de2c" alt="Access Profiles save and propagate dialog" width="1852" height="2146" data-path="media/access-profiles/access-profiles-save-and-propagate.png" />
</Frame>

* Check the fields to propagate: **Provider Configurations**, **Budgets**, **Rate Limit**, **Virtual
  MCPs**, **MCP Servers**, **MCP Tool Overrides**. - Click **Propagate** to apply. The response
  reports how many users were updated, failed, or skipped.

By default, propagation **preserves usage**: existing users keep their accumulated budget and rate-limit counters where the reset durations match.
