---
title: "Setting up auth"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/setting-up-auth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Setting up auth."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up-auth-2.md
---

# Setting up auth

> Source: https://docs.getbifrost.ai/quickstart/gateway/setting-up-auth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Setting up auth.

> Learn how to enable basic authentication for the Bifrost dashboard to secure your admin interface and API endpoints.

## Overview

Bifrost provides built-in authentication to protect your dashboard and admin API endpoints. When enabled, users must log in with credentials before accessing the dashboard or making admin API calls. This feature helps secure your Bifrost instance, especially when deployed in production environments.

Deleting MCP tool logs requires authenticated management access. Requests that bypass authentication because it is disabled, unconfigured, or whitelisted receive 403; enable authentication and remove the deletion endpoint from the auth whitelist before deleting logs.

> [!NOTE]
>
> Bifrost Enterprise: you do not need this password toggle if you use single sign-on. Configuring OAuth 2.0 /
> OIDC login or inbound SCIM 2.0 provisioning already counts as configured dashboard authentication, and it gates
> the dashboard and admin API the same way. See [User Provisioning](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md).

## Step 1: Navigate to Security Settings

1. Open your Bifrost dashboard
2. Go to Workspace → Config → Security tab
3. Scroll to the Password protect the dashboard section

Setting up auth

## Step 2: Enable Authentication

1. Toggle the Password protect the dashboard switch to enable authentication
2. Enter your Username in the admin username field
3. Enter your Password in the admin password field

> [!NOTE]
>
> The username and password fields are only enabled when the authentication toggle is turned on. Make sure to use a
> strong password for security.

> [!NOTE]
>
> Creating the first admin account: until an admin account exists, Bifrost's dashboard/admin API is reachable
> without a password from anyone who can route to it. To close that window, the first time you enable authentication
> on an instance you must also supply a Setup token. Your operator configures this value ahead of time via
> setup_token in config.json (accepts a literal value or an env.VAR_NAME / vault.path reference, same as
> admin_username/admin_password) or the BIFROST_SETUP_TOKEN environment variable. Paste that same value into
> the Setup token field that appears below the password field. The setup token is never persisted and is never
> printed to logs. If no setup token is configured, creating the first admin account is rejected until you set one
>
> * and because every node in a multi-node deployment reads the same configured value, there's no need to target a
>   specific node.

> [!NOTE]
>
> Setup token is required for version 2.0.0-prerelease3 and above.

> [!NOTE]
>
> Re-enabling authentication after disabling it: while authentication is switched off, the admin API is reachable
> without a password even though your admin account is still stored. To stop anyone who can reach the port from
> switching it back on with their own credentials, a PUT /api/config that re-enables authentication, or that changes
> admin_username / admin_password while it stays disabled, must prove control of the instance with either
> auth_config.current_password (the stored admin password) or the configured auth_config.setup_token. Requests made
> from an authenticated session (for example through Basic Auth) need neither.

## Step 3: Configure Inference Call Authentication (Optional)

By default, when authentication is enabled, all API calls (including inference calls) require authentication. You can optionally disable authentication for inference calls while keeping it enabled for the dashboard and admin API:

1. Enable the Disable authentication on inference calls toggle
2. When enabled:
   * Dashboard and admin API calls will still require authentication
   * Inference API calls (chat completions, embeddings, etc.) will not require authentication
   * MCP tool execution calls will still require authentication

> [!NOTE]
>
> This option is useful if you want to protect your dashboard and admin functions while allowing public access to
> inference endpoints.
