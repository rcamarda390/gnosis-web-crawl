---
title: "Creating API Keys: Management API Endpoints (cont. 3)"
category: api
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/api/procuring-api-keys.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use Creating API Keys: Management API Endpoints (cont. 3)."
relates_to:
  - by-subject/bifrost/api/bifrost-api-procuring-api-keys.md
  - by-subject/bifrost/api/bifrost-api-procuring-api-keys-2.md
  - by-subject/bifrost/api/bifrost-api-procuring-api-keys-4.md
---

# Creating API Keys

> Source: https://docs.getbifrost.ai/api/procuring-api-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Creating API Keys: Management API Endpoints (cont. 3).

## Management API Endpoints (cont. 3)

| Area | Endpoint patterns |
| - | - |
| Access profiles | /api/governance/access-profiles, /api/governance/access-profiles/{profile_id}, /api/governance/access-profiles/{profile_id}/activate, /api/governance/access-profiles/{profile_id}/deactivate, /api/governance/access-profiles/{profile_id}/clone, /api/governance/access-profiles/{profile_id}/propagate, /api/governance/access-profiles/{profile_id}/roles, /api/governance/access-profiles/{profile_id}/roles/{role_id}, /api/governance/access-profiles/{profile_id}/versions, /api/governance/access-profiles/{profile_id}/versions/{version}, /api/governance/access-profiles/{profile_id}/audit-logs, /api/governance/access-profiles/audit-logs, /api/governance/users/{user_id}/access-profiles, /api/governance/users/{user_id}/access-profiles/{profile_id}, /api/governance/users/{user_id}/access-profiles/{profile_id}/virtual-keys, /api/governance/users/{user_id}/access-profiles/virtual-keys/{vk_id}, /api/governance/users/{user_id}/access-profiles/{profile_id}/budgets/{budget_id}/override |
| Access profiles (deprecated aliases) | /api/access-profiles, /api/access-profiles/{profile_id}, /api/access-profiles/{profile_id}/activate, /api/access-profiles/{profile_id}/deactivate, /api/access-profiles/{profile_id}/clone, /api/access-profiles/{profile_id}/propagate, /api/access-profiles/{profile_id}/roles, /api/access-profiles/{profile_id}/roles/{role_id}, /api/access-profiles/{profile_id}/versions, /api/access-profiles/{profile_id}/versions/{version}, /api/access-profiles/{profile_id}/audit-logs, /api/access-profiles/audit-logs, /api/users/{user_id}/access-profiles, /api/users/{user_id}/access-profiles/{profile_id}, /api/users/{user_id}/access-profiles/{profile_id}/virtual-keys, /api/users/{user_id}/access-profiles/virtual-keys/{vk_id}, /api/users/{user_id}/access-profiles/{profile_id}/budgets/{budget_id}/override |

## Management API Endpoints (cont. 4)

| Area | Endpoint patterns |
| - | - |
| Logs and analytics | /api/logs, /api/logs/{id}, /api/logs/sessions/{session_id}, /api/logs/sessions/{session_id}/summary, /api/logs/stats, /api/logs/filterdata, /api/logs/dashboard, /api/logs/dropped, /api/logs/rankings, /api/logs/recalculate-cost, /api/logs/recalculate-cost/status, /api/logs/histogram, /api/logs/histogram/cost, /api/logs/histogram/tokens, /api/logs/histogram/models, /api/logs/histogram/latency, /api/logs/histogram/cost/by-provider, /api/logs/histogram/tokens/by-provider, /api/logs/histogram/latency/by-provider, /api/logs/histogram/cost/by-dimension, /api/logs/histogram/tokens/by-dimension, /api/logs/histogram/latency/by-dimension |
| MCP logs | /api/mcp-logs, /api/mcp-logs/{id}, /api/mcp-logs/stats, /api/mcp-logs/filterdata, /api/mcp-logs/histogram, /api/mcp-logs/histogram/cost, /api/mcp-logs/histogram/top-tools |
| MCP clients and sessions | /api/mcp/clients, /api/mcp/client, /api/mcp/client/{id}, /api/mcp/client/{id}/reconnect, /api/mcp/client/{id}/complete-oauth, /api/mcp/sessions, /api/mcp/sessions/{id}, /api/mcp/sessions/{id}/reauth, /api/mcp/per-user-headers/flows/{id}, /api/mcp/per-user-headers/credential/{id} |
| Virtual MCPs | /api/mcp/virtual-mcps, /api/mcp/virtual-mcps/{id}, /api/mcp/virtual-mcps/{id}/virtual-keys/{vkId} (deprecated alias: /api/mcp/tool-groups, /api/mcp/tool-groups/{id}) |
| OAuth management | /api/oauth/config/{id}, /api/oauth/config/{id}/status, /api/oauth/per-user/flows/{id}, /api/oauth/per-user/flows/{id}/start |
| Prompt repository | /api/prompt-repo/folders, /api/prompt-repo/folders/{id}, /api/prompt-repo/prompts, /api/prompt-repo/prompts/{id}, /api/prompt-repo/prompts/{id}/versions, /api/prompt-repo/versions/{id}, /api/prompt-repo/prompts/{id}/sessions, /api/prompt-repo/sessions/{id}, /api/prompt-repo/sessions/{id}/rename, /api/prompt-repo/sessions/{id}/commit |
