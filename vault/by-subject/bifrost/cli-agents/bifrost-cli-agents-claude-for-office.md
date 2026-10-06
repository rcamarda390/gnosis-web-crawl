---
title: "Claude for Office"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-for-office.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Claude for Office."
relates_to: ["bifrost-cli-agents-claude-for-office-2"]
---

# Claude for Office

> Source: https://docs.getbifrost.ai/cli-agents/claude-for-office.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Claude for Office.

> Use Claude for Office (Microsoft 365 add-in) with Bifrost to route requests through any provider with virtual keys, budget controls, and observability.

[Claude for Office](https://marketplace.microsoft.com/en-us/product/saas/wa200009404?tab=overview) is Anthropic's Microsoft 365 add-in that brings Claude directly into Word, Excel, PowerPoint, and Outlook. By routing Claude for Office through Bifrost, you get governance features like virtual keys, budget controls, rate limits, and built-in observability for all office-based AI usage across your organization.

<img src="https://mintcdn.com/bifrost/PxDhpmFdbEChRWH6/media/cli/claude-office-image-1.png?fit=max&auto=format&n=PxDhpmFdbEChRWH6&q=85&s=bc0d0b562780ccf320c4506ca33ed233" alt="Claude for Office with Bifrost" width="3998" height="2930" data-path="media/cli/claude-office-image-1.png" />

## Setup

### 1. Install the Add-in

Install the [Claude for Office add-in](https://marketplace.microsoft.com/en-us/product/saas/wa200009404?tab=overview) from the Microsoft AppSource marketplace within any Office application (Word, Excel, PowerPoint, or Outlook). Organization admins can also deploy it centrally via the Microsoft 365 admin center.

### 2. Log in and Select Enterprise Gateway

Open the Claude for Office add-in and log in to your account. On the login screen, select **Enterprise Gateway** as your connection method.

### 3. Configure the API Endpoint

Enter your Bifrost endpoint as the **Base URL**:

```
https://bifrost.example.com/anthropic
```

For local development:

```
http://localhost:8080/anthropic
```

### 4. Set Your API Key

Enter your Bifrost [virtual key](/features/governance/virtual-keys) or Anthropic API key in the **API Key** field.

### 5. Whitelist Required Headers

<Note>
  If your Allowed Headers are already set to `*`, you can skip this step.
</Note>

Claude for Office requires the following headers to be in the Allowed Headers list. Go to **Settings > Client Settings** and add them as a comma-separated list:

```
anthropic-dangerous-direct-browser-access, anthropic-version, content-type, user-agent, x-api-key, x-stainless-arch, x-stainless-helper-method, x-stainless-lang, x-stainless-os, x-stainless-package-version, x-stainless-retry-count, x-stainless-runtime, x-stainless-runtime-version, x-stainless-timeout
```

### 6. Enable CORS

<Note>
  If your Allowed Origins are already set to `*`, you can skip this step.
</Note>

Claude for Office makes requests from the `pivot.claude.ai` domain. Go to **Settings > Client Settings** and add the following origin to your Allowed Origins list:

```
https://pivot.claude.ai
```

You're all set - Claude for Office will now route all requests through Bifrost.

## How It Works

Claude for Office uses the Anthropic Messages API natively. Bifrost exposes a fully compatible Anthropic API at the `/anthropic` path, so the add-in works without any additional configuration beyond pointing it at your Bifrost instance.

Bifrost automatically handles:

* **Model routing** - requests are routed to the correct provider based on the model name
* **Tool stripping** - server-side tools like `code_execution`, `web_search`, and `web_fetch` are automatically stripped to prevent API conflicts
* **Model metadata** - token limits and capabilities are returned in list models responses for proper model selection in the add-in
