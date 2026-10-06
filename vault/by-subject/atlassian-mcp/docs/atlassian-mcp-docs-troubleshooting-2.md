---
title: "Troubleshooting: Authentication Errors"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/troubleshooting.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Troubleshooting: Authentication Errors."
relates_to: ["atlassian-mcp-docs-troubleshooting", "atlassian-mcp-docs-troubleshooting-3"]
---

# Troubleshooting

> Source: https://mcp-atlassian.soomiles.com/docs/troubleshooting.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Troubleshooting: Authentication Errors.

## Authentication Errors

<AccordionGroup>
  <Accordion title="401 Unauthorized — API Token">
    **Cause:** Invalid or expired API token.

    **Fix:**

    1. Verify your API token at [id.atlassian.com/manage-profile/security/api-tokens](https://id.atlassian.com/manage-profile/security/api-tokens)
    2. Ensure `JIRA_USERNAME` matches the email associated with the token
    3. Check that the token hasn't been revoked

    ```bash theme={null}
    # Test your credentials
    curl -u "your.email@example.com:your_api_token" \
      "https://your-instance.atlassian.net/rest/api/2/myself"
    ```
  </Accordion>

  <Accordion title="401 Unauthorized — Confluence attachment / image download (Cloud)">
    **Symptom:** Reading pages works, but `confluence_get_page_images` returns
    `downloaded: 0` (every image `"Fetch failed"`) and `confluence_download_attachment` /
    `confluence_download_content_attachments` fail. Logs show
    `401 ... /wiki/download/attachments/...`.

    **Cause:** Confluence Cloud removed the legacy `/download/attachments/...` endpoint
    (changelog [CHANGE-2735](https://developer.atlassian.com/cloud/confluence/changelog/) /
    ["Deprecation of /download/attachments/ APIs"](https://community.developer.atlassian.com/t/deprecation-of-download-attachments-apis/94448)).
    It now returns 401 for API-token / scoped-token auth, while metadata endpoints keep working.

    **Fix:** On Cloud this is handled automatically — downloads use the v1 REST endpoint
    `/rest/api/content/{id}/child/attachment/{aid}/download`. To force the behaviour, set
    `CONFLUENCE_ATTACHMENT_DOWNLOAD_USE_V1=true` (or `false` to keep the legacy link).
  </Accordion>

  <Accordion title="401 Unauthorized — Personal Access Token (PAT)">
    **Cause:** Invalid PAT or PAT doesn't have required permissions.

    **Fix:**

## Authentication Errors (cont. 1)

    1. Create a new PAT in your Jira/Confluence profile settings
    2. Ensure the PAT has sufficient permissions for the operations you need
    3. Note: Server/DC limits PAT count (max 10 per user)

    ```bash theme={null}
    # Test PAT authentication
    curl -H "Authorization: Bearer your_pat_token" \
      "https://jira.your-company.com/rest/api/2/myself"
    ```
  </Accordion>

  <Accordion title="403 Forbidden">
    **Cause:** Your account doesn't have permission for the requested operation.

    **Fix:**

    * Verify your Jira/Confluence project permissions
    * For write operations, ensure your account has edit permissions
    * For admin-only fields, you may need project admin access
    * Check if `READ_ONLY_MODE=true` is blocking write tools
  </Accordion>

  <Accordion title="OAuth Token Expired">
    **Cause:** OAuth access token has expired and refresh failed.

    **Fix:**

    1. Re-run the OAuth setup: `mcp-atlassian --oauth-setup`
    2. Ensure your app has `offline_access` scope for refresh tokens
    3. Check if the OAuth app is still active in your Atlassian developer console
  </Accordion>
</AccordionGroup>
