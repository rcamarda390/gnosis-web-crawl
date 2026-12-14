---
title: "Setting up auth: Step 4: Configure Whitelisted Routes (Optional)"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/setting-up-auth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Setting up auth: Step 4: Configure Whitelisted Routes (Optional)."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up-auth.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up-auth-3.md
---

# Setting up auth

> Source: https://docs.getbifrost.ai/quickstart/gateway/setting-up-auth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Setting up auth: Step 4: Configure Whitelisted Routes (Optional).

## Step 4: Configure Whitelisted Routes (Optional)

You can configure specific routes that bypass the authentication middleware entirely. Requests to these routes will not require authentication, even when auth is enabled.

1. Scroll to the Whitelisted Routes section
2. Enter a comma-separated list of routes in the textarea

Whitelisted Routes Configuration

Wildcard support: Routes ending with * are treated as prefix matches. For example, /api/webhook* will match /api/webhook, /api/webhook/v1, /api/webhook/github, etc.

Example values:

```
/api/custom-webhook, /api/public-endpoint, /api/webhook*
```

> [!NOTE]
>
> System routes like /health, /api/session/login, /api/session/is-auth-enabled, /api/oauth/callback, and
> /api/info are always whitelisted regardless of this setting. Whitelisted routes only apply to dashboard and admin
> API endpoints - inference endpoints have their own toggle (see Step 3).

## Step 5: Save Changes

1. Click Save Changes to apply your authentication settings
2. Changes take effect immediately - no restart required

## Logging In

Once authentication is enabled:

1. Navigate to your Bifrost dashboard URL
2. You will be automatically redirected to the login page
3. Enter your configured username and password
4. Click Sign in

After successful login, you'll be redirected to the dashboard. Your session will remain active for 30 days, and you'll need to log in again after the session expires.

## Authentication Methods

Bifrost supports different authentication methods depending on the type of request:

## Dashboard Access

* Bearer Token Authentication: The dashboard uses Bearer token authentication
* Tokens are automatically managed through the login session
* Tokens are stored in browser localStorage and sent with each API request

## API Calls

When authentication is enabled, API calls can be made using

* Basic Authentication: Username and password encoded as base64 via HTTP Basic auth
* Bearer Token: Session token issued after login (Bearer token from session)

When authentication is enabled for inference calls (i.e., the "Disable authentication on inference calls" toggle is OFF), inference calls can be made using:

* Basic Authentication: Username and Password in Basic auth
* Bearer Token: base64 string of username:password as bearer token

> [!NOTE]
>
> Enterprise: IdP tokens are also accepted. On Bifrost Enterprise with [SSO configured](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md), anywhere you can authenticate an inference call with a virtual key, you also have the option of sending a token issued by your identity provider: Authorization: Bearer <idp-token>. Bifrost validates it against your configured IdP and attributes the request to that user, applying their access profile, budgets, and rate limits. With [enforce_auth_on_inference](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md) on, a first-time user is provisioned on their first request. Send the token in the Authorization header; x-api-key and x-bf-vk carry virtual keys only. If a request carries both, [dual_credential_conflict_behavior](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md) decides which is used.

## Whitelisted Routes

When a route is added to the whitelisted routes list in Security settings, requests to that path bypass authentication entirely - no Basic Auth or Bearer Token is required. This applies only to dashboard and admin API endpoints. Inference endpoints are controlled separately via the "Disable authentication on inference calls" toggle.

## Example: Using Basic Auth for Inference Calls

```bash theme={null}
# Using curl with Basic Auth
curl -X POST http://localhost:8080/v1/chat/completions \
  -u "your-username:your-password" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai/gpt-4o",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```
