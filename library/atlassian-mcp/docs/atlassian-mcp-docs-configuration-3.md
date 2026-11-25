---
title: "Configuration: Deferred Credentials"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/configuration.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Configuration: Deferred Credentials."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-configuration.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-configuration-2.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-configuration-4.md
---

# Configuration

> Source: https://mcp-atlassian.soomiles.com/docs/configuration.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuration: Deferred Credentials.

## Deferred Credentials

Use a *_COMMAND variable instead of storing its token directly. MCP Atlassian
runs the command on the first tool call for that service, trims its standard
output, and reuses the result for the rest of the process. Startup and tool
listing don't run the command.

```bash theme={null}
JIRA_URL=https://company.atlassian.net
JIRA_USERNAME=user@company.com
JIRA_API_TOKEN_COMMAND='gopass show -o my/jira/token'
```

| Variable | Description |
| - | - |
| JIRA_API_TOKEN_COMMAND | Command that returns a Jira API token (Cloud or Server/DC basic auth) |
| JIRA_PERSONAL_TOKEN_COMMAND | Command that returns a Jira PAT (Server/DC) |
| CONFLUENCE_API_TOKEN_COMMAND | Command that returns a Confluence API token (Cloud or Server/DC basic auth) |
| CONFLUENCE_PERSONAL_TOKEN_COMMAND | Command that returns a Confluence PAT (Server/DC) |
| CREDENTIAL_COMMAND_TIMEOUT | Positive integer timeout in seconds (default: 30) |

The plain token variable takes precedence over its *_COMMAND counterpart.
API token commands still require the matching *_USERNAME. Commands run
without an implicit shell; invoke one explicitly (for example, sh -c '...')
if you need pipes or redirects. Standard input is closed, so a helper can't
read from it — this keeps it from consuming the MCP stdio transport.

On Server/Data Center, *_PERSONAL_TOKEN_COMMAND outranks static
username/API-token basic auth, matching the precedence a plain
*_PERSONAL_TOKEN would have. If the command then fails, the eagerly loaded
configuration is used instead, so a locked secret store can't take down a
server that has other working credentials. On Cloud, OAuth still outranks
*_API_TOKEN_COMMAND, and the command is never run in that case.

## Deferred Credentials (cont. 1)

> [!NOTE]
>
> On Windows the command string is passed to CreateProcess unparsed, so use
> double quotes (op read "op://Vault/Jira PAT/credential") — POSIX single
> quotes don't quote there. .bat, .cmd, and PowerShell helpers need an
> explicit cmd /c or powershell -NoProfile -Command prefix. On POSIX,
> arguments follow shlex rules.

## Filtering Options

| Variable | Description | Example |
| - | - | - |
| JIRA_PROJECTS_FILTER | Limit to specific Jira projects | PROJ,DEV,SUPPORT |
| CONFLUENCE_SPACES_FILTER | Limit to specific Confluence spaces | DEV,TEAM,DOC |
| ENABLED_TOOLS | Enable only specific tools | confluence_search,jira_get_issue |
| TOOLSETS | Enable tool groups (see Toolset Filtering) | default, legacy, all, default,jira_agile |

With JIRA_PROJECTS_FILTER set, search results are limited to the listed projects,
and a JQL query is refused when it names an issue of another project where JQL
expects an issue: the value of key, issuekey, issue, id, parent or an
Epic Link or Parent Link field (by name, ID or cf[N]), and the issue argument of
linkedIssues() and similar functions. An issue ID in those places is refused as
well; use issue keys. When the field list cannot be read, a key-shaped or numeric
value of a custom field is refused too. Jira itself still evaluates saved filters
(filter = 123), JQL functions added by apps, CHANGED FROM/TO values, functions
nested inside function arguments, and project names in the query, so the filter
does not stop those from selecting in-scope issues by their relation to other
projects. Use Jira permissions for that.
