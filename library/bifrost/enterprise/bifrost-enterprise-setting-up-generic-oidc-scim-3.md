---
title: "Setup SCIM: How sync works"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-generic-oidc/scim.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Setup SCIM: How sync works."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-generic-oidc-scim.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-generic-oidc-scim-2.md
---

# Setup SCIM

> Source: https://docs.getbifrost.ai/enterprise/setting-up-generic-oidc/scim.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Setup SCIM: How sync works.

## How sync works

Real-time push - your IdP pushes user and group changes to Bifrost immediately when they occur.

OIDC session refresh - when a session expires, Bifrost refreshes it with your IdP. In both mode it re-applies the fresh claims; in SCIM only mode the claims are ignored. Removing users is SCIM's job while SCIM Provisioning is on, so make sure your IdP pushes deactivations.

## Troubleshooting

Test Connection fails - verify the SCIM Base URL has no trailing slash and the token matches exactly what Bifrost generated. Rotate the token in Bifrost and update your IdP.

Users are provisioned but have no role - SCIM provisions the user record; role assignment comes from attribute mappings in the OIDC provider. Confirm your Attribute-to-Role mappings are set and the relevant claims appear in the JWT at login time.

Groups are not syncing - confirm group push is enabled in your IdP's provisioning settings. Some IdPs require groups to be enabled separately from user sync.

401 Unauthorized from Bifrost SCIM endpoint - the provisioning token is incorrect or has been rotated. Generate a new token in Bifrost (Provider Configuration → Rotate Token) and update your IdP.

409 Conflict when provisioning a user - the user already exists in Bifrost (provisioned via OIDC login). Bifrost will merge the records on the next PATCH request from your IdP.
