---
title: "Troubleshooting: Field and Data Errors"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/troubleshooting.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Troubleshooting: Field and Data Errors."
relates_to: ["atlassian-mcp-docs-troubleshooting", "atlassian-mcp-docs-troubleshooting-2", "atlassian-mcp-docs-troubleshooting-4"]
---

# Troubleshooting

> Source: https://mcp-atlassian.soomiles.com/docs/troubleshooting.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Troubleshooting: Field and Data Errors.

## Field and Data Errors

<AccordionGroup>
  <Accordion title="Field 'customfield_XXXXX' not found">
    **Cause:** Custom field ID doesn't exist or isn't available on the issue type.

    **Fix:**

    1. Use `jira_search_fields` to find the correct field ID
    2. Check if the field is available on the target issue type's screen
    3. Custom field IDs differ between Cloud and Server/DC instances

    ```json theme={null}
    jira_search_fields: {"keyword": "story points"}
    ```
  </Accordion>

  <Accordion title="String should match pattern — issue_key / project_key rejected">
    **Symptom:** A tool call fails before reaching Jira with a validation error such as
    `project_key: String should match pattern '^[A-Z][A-Z0-9_]+$'`, even though the
    project exists and the key is correct.

    **Cause:** `issue_key` and `project_key` arguments are validated against a regex
    first. The defaults require an uppercase letter followed by at least one more
    character, which is the fixed Cloud format. Server/Data Center instances configure
    their own `jira.projectkey.pattern` and may allow keys the defaults reject — a
    leading digit (`4ME`), a single character, or lowercase.

    **Fix:** Widen the patterns to match your instance, then restart the server (they
    are read once at startup):

    ```bash theme={null}
    JIRA_ISSUE_KEY_PATTERN=^[A-Z0-9][A-Z0-9_]*-\d+(?:-\d+)*$
    JIRA_PROJECT_KEY_PATTERN=^[A-Z0-9][A-Z0-9_]*$
    ```

    See [Jira Key Validation](/docs/configuration#jira-key-validation).
  </Accordion>

  <Accordion title="Issue type not found or not available">
    **Cause:** The specified issue type doesn't exist in the project.

    **Fix:**

    * Use `jira_get_all_projects` to see available issue types per project
    * Issue type names are case-sensitive
    * Some issue types (e.g., "Epic") may require specific project configurations
  </Accordion>

  <Accordion title="Attachment too large">
    **Cause:** File exceeds the 50MB attachment limit.

    **Fix:**

## Field and Data Errors (cont. 1)

    * MCP Atlassian limits inline attachment downloads to 50MB
    * For larger files, access attachments directly via the Jira/Confluence web UI
    * Consider compressing files before uploading
  </Accordion>
</AccordionGroup>

## Rate Limiting

<AccordionGroup>
  <Accordion title="429 Too Many Requests">
    **Cause:** You've exceeded the Atlassian API rate limit.

    **Fix:**

    * Atlassian Cloud: \~100 requests per minute per user (varies)
    * Server/DC: depends on instance configuration
    * Add delays between bulk operations
    * Use batch tools (`jira_batch_create_issues`, `jira_batch_get_changelogs`) instead of individual calls
    * Consider using `ENABLED_TOOLS` to limit which tools are available
  </Accordion>
</AccordionGroup>

## Connection Issues

<AccordionGroup>
  <Accordion title="SSL Certificate Verification Failed">
    **Cause:** Server/DC instance uses a self-signed or internal CA certificate.

    **Fix:**

    ```bash theme={null}
    # Disable SSL verification (not recommended for production)
    JIRA_SSL_VERIFY=false
    CONFLUENCE_SSL_VERIFY=false
    ```

    For mTLS (mutual TLS) authentication, set either a combined cert/key PEM:

    ```bash theme={null}
    JIRA_CLIENT_CERT=/path/to/client-combined.pem
    ```

    Or set separate certificate and key files:

    ```bash theme={null}
    JIRA_CLIENT_CERT=/path/to/client-cert.pem
    JIRA_CLIENT_KEY=/path/to/client-key.pem
    ```
  </Accordion>

  <Accordion title="Connection Timeout">
    **Cause:** Atlassian instance is unreachable or slow to respond.

    **Fix:**

    * Default timeout is 75 seconds
    * Increase timeout for slow instances:

    ```bash theme={null}
    JIRA_TIMEOUT=120
    CONFLUENCE_TIMEOUT=120
    ```

    * Check if a proxy is required:

    ```bash theme={null}
    HTTPS_PROXY=https://proxy.example.com:8443
    ```

    * If your network uses PAC/WPAD, enable it explicitly:

    ```bash theme={null}
    ATLASSIAN_PROXY_WPAD_ENABLE=true
    ATLASSIAN_PROXY_WPAD_URL=http://wpad/wpad.dat
    ```
  </Accordion>
</AccordionGroup>
