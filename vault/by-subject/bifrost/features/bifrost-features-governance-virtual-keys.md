---
title: "Virtual Keys"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/virtual-keys.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Virtual Keys."
relates_to: ["bifrost-features-governance-virtual-keys-2"]
---

# Virtual Keys

> Source: https://docs.getbifrost.ai/features/governance/virtual-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Virtual Keys.

> Virtual keys are a way to manage access to your AI models.

## Overview

Virtual Keys are the primary governance entity in Bifrost. Users and applications authenticate using the given headers to access virtual keys and get specific access permissions, budgets, and rate limits.

**Allowed Headers:**

* `x-bf-vk` - Virtual key header, eg. `sk-bf-*`
* `Authorization` - Authorization header, eg. `Bearer sk-bf-*` (OpenAI style)
* `x-api-key` - API key header, eg. `sk-bf-*` (Anthropic style)
* `x-goog-api-key` - API key header, eg. `sk-bf-*` (Google Gemini style)
* `api-key` - API key header, eg. `sk-bf-*` (Azure OpenAI style)

<Note>Old virtual keys(without `sk-bf-*` prefix) are only supported by `x-bf-vk` header.</Note>

**Key Features:**

* **Access Control** - Model and provider filtering
* **Cost Management** - Independent budgets (checked along with team/customer budgets if attached)
* **Budget Overrides** - Temporarily add spending capacity without changing the base budget
* **Rate Limiting** - Token and request-based throttling (VK-level only)
* **Key Restrictions** - Limit VK to specific provider API keys (if configured, VK can only use those keys)
* **Exclusive Attachment** - Belongs to either one team OR one customer OR neither (mutually exclusive)
* **Active/Inactive Status** - Enable/disable access instantly

## Configuration

<Tabs group="config-method">
  <Tab title="Web UI">
    1. Go to **Virtual Keys**
    2. Click on **Add Virtual Key** button

           <img src="https://mintcdn.com/bifrost/haPSvjWru9cl-Jd-/media/ui-virtual-key.png?fit=max&auto=format&n=haPSvjWru9cl-Jd-&q=85&s=9ab9655c5274e17974352ab1c5452142" alt="Virtual Key Creation" width="3492" height="2358" data-path="media/ui-virtual-key.png" />

    **Budget Settings:**

    * **Max Limit**: Dollar amount (e.g., `10.50`)
    * **Reset Duration**: `1m`, `1h`, `1d`, `1w`, `1M`, `1Q`, `1Y`
    * **Calendar aligned** (optional): When enabled, the budget resets at calendar boundaries in UTC (day/week/month/quarter/year) instead of on a rolling window. Only applies to day/week/month/quarter/year periods. See [Budget and Limits](./budget-and-limits#calendar-aligned-budgets).

    **Rate Limits:**

    * **Token Limit**: Max tokens per period
    * **Request Limit**: Max requests per period
    * **Reset Duration**: Reset frequency for each limit

    **Associations:**

    * **Team**: Assign to existing team (mutually exclusive with customer)
    * **Customer**: Assign to existing customer (mutually exclusive with team)

    **Expiry** (optional): Pick **Never**, a preset (30 min to 7 days), or a custom date and time. See [Key Expiry](#key-expiry).

    3. Click **Create Virtual Key**
  </Tab>

  <Tab title="API">
    **Create Virtual Key (attached to team):**
