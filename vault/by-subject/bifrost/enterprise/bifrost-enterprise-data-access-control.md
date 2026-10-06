---
title: "Data Access Control (DAC)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/data-access-control.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Data Access Control (DAC)."
relates_to: ["bifrost-enterprise-data-access-control-2"]
---

# Data Access Control (DAC)

> Source: https://docs.getbifrost.ai/enterprise/data-access-control.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Data Access Control (DAC).

> Restrict row-level visibility of configuration and operational data based on the authenticated caller's role, team, and identity.

## Overview

Data Access Control (DAC) decides **which rows** a user is allowed to see and act on inside Bifrost Enterprise. It complements Role-Based Access Control: RBAC controls **what operations** a user can perform; DAC scopes the **result set** of those operations to the rows the user is entitled to view.

**Key benefits:**

* **Row-level isolation** - A developer on Team A cannot see virtual keys, prompts, or routing rules owned by Team B unless their role grants broader scope.
* **Role-driven** - Each role carries a data access scope that determines what its members see.
* **Migration-safe** - Rows created before DAC was adopted remain visible by default, so adopting DAC on an existing install does not silently hide data.
* **Inference-aware** - Inference requests authenticated with a virtual key are scoped to the virtual key's owner, so per-key calls behave consistently with dashboard sessions.

<Info>
  DAC scope is configured on the **role**, not on individual users. For the underlying API contract
  (create role, update role, assign role to user, manage permissions), see the [API
  Reference](/api-reference). All role and permission endpoints are tagged **RBAC**.
</Info>

***

## The three scopes

Every role in Bifrost Enterprise has a data access scope with one of three values:

| Scope | Value | Meaning |
| - | - | - |
| <Icon icon="user" size={16} /> **Own data** | `own-data` | Members see only rows they personally created or own. Virtual keys assigned to them, prompts they authored, logs they produced. |
| <Icon icon="users" size={16} /> **Team data** | `team-data` | Members see their own rows plus every row created by any user on any team they belong to. |
| <Icon icon="globe" size={16} /> **All data** | `all-data` | No row filtering. Members see everything across the workspace. This is the default for system roles such as `Admin`. |

## What gets scoped

DAC tracks ownership on every row created through the dashboard or API. When a user makes a request, Bifrost determines who is asking, looks up the membership context (team, business unit, customer), and filters every query so the result set matches the role's scope.

Resources that participate in scoping include virtual keys, prompts, teams, customers, routing rules, access profiles, guardrail configurations, business units, MCP clients, Virtual MCPs, projects, and API keys. Resources without an ownership concept (system-wide configuration, supported provider list) are not scoped.

## Identity resolution

Bifrost resolves the caller's identity at two entry points:

* **Dashboard / API path (user authenticated)** - The session or token carries the user's ID. Their role, team memberships, and derived customer / business unit IDs are used to build the scope.
* **Inference path** - The request carries no dashboard session, only a credential. Bifrost accepts three credential types and resolves each to an identity, after which the same scope logic applies:
  * **Virtual key** - looked up to its owner: if owned by a user, the user's scope applies; if owned only by a team, a team-scoped view applies; if the key is global with no owner, no scoping is applied and the request behaves as workspace-wide.
  * **API key** - resolved to the API key's owner user, along with their role and team memberships.
  * **User token (JWT)** - claims in the token identify the user directly; their role and team memberships drive the scope just like a dashboard session.

This means a `team-data` user's credential (virtual key, API key, or JWT), when called server-to-server, cannot see another team's prompts even though no dashboard session is attached to the request.
