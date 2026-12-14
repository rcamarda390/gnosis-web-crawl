---
title: "Virtual Keys"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/virtual-keys.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Virtual Keys."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys-2.md
---

# Virtual Keys

> Source: https://docs.getbifrost.ai/features/governance/virtual-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Virtual Keys.

> Virtual keys are a way to manage access to your AI models.

## Overview

Virtual Keys are the primary governance entity in Bifrost. Users and applications authenticate using the given headers to access virtual keys and get specific access permissions, budgets, and rate limits.

Allowed Headers:

* x-bf-vk - Virtual key header, eg. sk-bf-*
* Authorization - Authorization header, eg. Bearer sk-bf-* (OpenAI style)
* x-api-key - API key header, eg. sk-bf-* (Anthropic style)
* x-goog-api-key - API key header, eg. sk-bf-* (Google Gemini style)
* api-key - API key header, eg. sk-bf-* (Azure OpenAI style)

> [!NOTE]
>
> Old virtual keys(without sk-bf-* prefix) are only supported by x-bf-vk header.

> [!NOTE]
>
> Enterprise: IdP tokens are also accepted. Virtual keys remain the standard way to authenticate. On Bifrost Enterprise with [SSO configured](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md), you can also authenticate with a token issued by your identity provider: Authorization: Bearer <idp-token>. Bifrost validates the token and attributes the request to that user, applying their access profile, budgets, and rate limits. Use the Authorization header for IdP tokens; the other headers above carry virtual keys only. See [Setting up auth](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up-auth.md) for details.

Key Features:

* Access Control - Model and provider filtering
* Cost Management - Independent budgets (checked along with team/customer budgets if attached)
* Budget Overrides - Temporarily add spending capacity without changing the base budget
* Rate Limiting - Token and request-based throttling (VK-level only)
* Key Restrictions - Limit VK to specific provider API keys (if configured, VK can only use those keys)
* Exclusive Attachment - Belongs to either one team OR one customer OR neither (mutually exclusive). In Enterprise, a key can also belong to a business unit or a user, still only one owner
* Active/Inactive Status - Enable/disable access instantly

## Configuration

> [tab] Web UI
>
> 1. Go to Virtual Keys
> 2. Click on Add Virtual Key button
>
>    Virtual Key Creation
>
> Budget Settings:
>
> * Max Limit: Dollar amount (e.g., 10.50)
> * Reset Duration: 1m, 1h, 1d, 1w, 1M, 1Q, 1Y
> * Calendar aligned (optional): When enabled, the budget resets at calendar boundaries in UTC (day/week/month/quarter/year) instead of on a rolling window. Only applies to day/week/month/quarter/year periods. See [Budget and Limits](by-subject/bifrost/features/bifrost-features-governance-budget-and-limits.md).
>
> Rate Limits:
>
> * Token Limit: Max tokens per period
> * Request Limit: Max requests per period
> * Reset Duration: Reset frequency for each limit
>
> Associations:
>
> * Team: Assign to existing team (mutually exclusive with customer)
> * Customer: Assign to existing customer (mutually exclusive with team)
>
> Expiry (optional): Pick Never, a preset (30 min to 7 days), or a custom date and time. See Key Expiry.
>
> Content logging (optional): Inherit gateway setting (default), Off for this key, or On for this key. See Content logging per key.
>
> 3. Click Create Virtual Key
