---
title: "Troubleshooting"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/troubleshooting.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Troubleshooting."
relates_to: ["atlassian-mcp-docs-troubleshooting-2"]
---

# Troubleshooting

> Source: https://mcp-atlassian.soomiles.com/docs/troubleshooting.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Troubleshooting.

> Fix auth errors (401/403), field issues, rate limiting, SSL problems, and debug MCP Atlassian connections

## Common Issues

<AccordionGroup>
  <Accordion title="Authentication Failures (Cloud)">
    * Ensure you're using API tokens, not your account password
    * Verify the token hasn't expired
    * Check that `JIRA_USERNAME` / `CONFLUENCE_USERNAME` is your email address
  </Accordion>

  <Accordion title="Authentication Failures (Server/Data Center)">
    * Verify your Personal Access Token is valid and not expired
    * For older Confluence servers, try basic auth with `CONFLUENCE_USERNAME` and `CONFLUENCE_API_TOKEN` (where token is your password)
  </Accordion>

  <Accordion title="SSL Certificate Issues">
    mcp-atlassian uses the OS native trust store by default (via
    [truststore](https://truststore.readthedocs.io/)), so certificates
    signed by enterprise CAs installed in Windows Certificate Store,
    macOS Keychain, or the Linux system CA bundle are trusted
    automatically.

    If you still see SSL errors with **self-signed** certificates that
    are **not** in the OS trust store, disable verification:

    ```bash theme={null}
    JIRA_SSL_VERIFY=false
    CONFLUENCE_SSL_VERIFY=false
    ```

    To disable the OS trust store integration (fall back to the bundled
    certifi CA bundle):

    ```bash theme={null}
    MCP_ATLASSIAN_USE_SYSTEM_TRUSTSTORE=false
    ```
  </Accordion>

  <Accordion title="Permission Errors">
    Ensure your Atlassian account has sufficient permissions to access the spaces/projects you're targeting.
  </Accordion>
</AccordionGroup>

## Debugging

### Enable Verbose Logging

```bash theme={null}
# Standard verbose
MCP_VERBOSE=true

# Debug level (includes request details)
MCP_VERY_VERBOSE=true

# Log to stdout instead of stderr
MCP_LOGGING_STDOUT=true
```

### View Logs

<Tabs>
  <Tab title="macOS">
    ```bash theme={null}
    tail -n 20 -f ~/Library/Logs/Claude/mcp*.log
    ```
  </Tab>

  <Tab title="Windows">
    ```cmd theme={null}
    type %APPDATA%\Claude\logs\mcp*.log | more
    ```
  </Tab>
</Tabs>

### MCP Inspector

Test your configuration interactively:

```bash theme={null}
# With uvx
npx @modelcontextprotocol/inspector uvx mcp-atlassian

# With local development version
npx @modelcontextprotocol/inspector uv --directory /path/to/mcp-atlassian run mcp-atlassian
```

## Debugging Custom Headers

### Verify Headers Are Applied

1. Enable debug logging:
   ```bash theme={null}
   MCP_VERY_VERBOSE=true
   MCP_LOGGING_STDOUT=true
   ```

2. Check logs for header confirmation:
   ```
   DEBUG Custom headers applied: {'X-Forwarded-User': '***', 'X-ALB-Token': '***'}
   ```

### Correct Header Format

```bash theme={null}
# Correct
JIRA_CUSTOM_HEADERS=X-Custom=value1,X-Other=value2

# Incorrect (extra quotes)
JIRA_CUSTOM_HEADERS="X-Custom=value1,X-Other=value2"

# Incorrect (colon instead of equals)
JIRA_CUSTOM_HEADERS=X-Custom: value1,X-Other: value2

# Incorrect (spaces around equals)
JIRA_CUSTOM_HEADERS=X-Custom = value1
```

<Note>
  Header values containing sensitive information are automatically masked in logs.
</Note>
