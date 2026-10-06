---
title: "How Identity Sync Works"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/how-identity-sync-works.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use How Identity Sync Works."
relates_to: ["bifrost-enterprise-how-identity-sync-works-2"]
---

# How Identity Sync Works

> Source: https://docs.getbifrost.ai/enterprise/how-identity-sync-works.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use How Identity Sync Works.

> A behind-the-scenes look at how Bifrost keeps users, roles, teams, and business units in sync with your identity provider - the sync paths, how often each runs, how claims are read, and what changes when SCIM is enabled.

## Overview

This page explains **how** Bifrost keeps its picture of your organization in sync with your identity provider (IdP). If you're setting up a provider for the first time, start with [User Provisioning](./user-provisioning) and your [IdP setup guide](./user-provisioning#supported-identity-providers). This page is for teams who want to understand the mechanics: which events trigger a sync, how often each runs, how a user's roles and teams are actually decided, and what changes when you turn on SCIM.

**Inbound SCIM** gives your IdP a second, real-time channel to push user and group changes directly. When SCIM is enabled, it can become the authoritative source and the claim engine steps back - described in [When SCIM is enabled](#when-scim-is-enabled).

***

## The sync paths at a glance

Bifrost updates a user's identity through five distinct paths. Four are **pull** paths (Bifrost reads claims from an IdP token or directory); one is a **push** path (your IdP sends changes to Bifrost).

| Path | What triggers it | How often | What it does |
| - | - | - | - |
| **1. Login** | A user completes SSO sign-in | Once per interactive login | Creates or updates the user, then derives role + teams + business units from the sign-in token's claims. |
| **2. Dashboard token refresh** | The dashboard's access token nears expiry | On demand, as sessions age | Silently refreshes the token server-side and re-derives role/teams/BUs, so an IdP change lands without forcing the user to sign in again. |
| **3. In-request session refresh** | An authenticated request arrives after the session's lifetime has elapsed | On demand, driven by session lifetime (not a timer) | Same as token refresh, but happens inline on a live request. While the session is still valid, Bifrost trusts it with **zero** IdP round-trips. |
| **4. Background reconciliation** | A scheduled sweep | Every **24 hours** | Re-derives role/teams/BUs for active users and deprovisions users the IdP no longer recognizes. Skipped entirely when SCIM is configured. |
| **5. SCIM push** | Your IdP sends a SCIM operation | Real time | Applies user attributes or group memberships from the SCIM payload and recomputes the user's role from everything SCIM currently knows. |

There is also **bulk directory import** - an admin-triggered action that pages through your IdP's directory API to import many users at once. It's on-demand rather than a recurring path, and is covered in [Bulk user provisioning](./user-provisioning#bulk-user-provisioning).

<Note>
  Paths 1–4 read **claims** - the fields inside a signed token or a directory record. Path 5 reads a **SCIM resource** your IdP sends. They converge on the same data model but take different routes to get there.
</Note>

***
