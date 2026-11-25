---
title: "GitLab MCP server tools: save_vulnerability"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: save_vulnerability."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-34.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-36.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: save_vulnerability.

## save_vulnerability

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/613026) in GitLab 19.4.

This tool is part of the [code_security](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Performs write operations on a vulnerability in a GitLab project.

This tool is listed only when the licensed feature is available for you.
For more information, see [select tool groups](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md).

| Parameter            | Type   | Required | Description |
|----------------------|--------|----------|-------------|
| action             | string | Yes      | Operation to perform. One of dismiss, confirm, revert_to_detected, update_severity, or create_issue. |
| vulnerability_id   | string | Yes      | Numeric ID of the vulnerability (for example, 567). |
| comment            | string | No       | Explanation for the action. Required when action is update_severity. |
| dismissal_reason   | string | No       | Reason for dismissal. One of ACCEPTABLE_RISK, FALSE_POSITIVE, MITIGATING_CONTROL, USED_IN_TESTS, or NOT_APPLICABLE. Use only when action is dismiss. |
| severity           | string | No       | New severity level. One of INFO, UNKNOWN, LOW, MEDIUM, HIGH, or CRITICAL. Required when action is update_severity. |
| project_full_path  | string | No       | Full path of the project (for example, namespace/project). Required when action is create_issue. |

Examples:

- Dismiss a vulnerability:

  ```plaintext
  Dismiss vulnerability 123 with reason FALSE_POSITIVE
  ```

- Confirm a vulnerability:

  ```plaintext
  Mark vulnerability 456 as confirmed
  ```

- Revert to detected:

  ```plaintext
  Revert vulnerability 789 back to detected state
  ```

- Update severity:

  ```plaintext
  Change severity of vulnerability 321 to CRITICAL with comment "Reassessed based on new intel"
  ```

- Create an issue:

## save_vulnerability (cont. 1)

  ```plaintext
  Create an issue for vulnerability 654 in project gitlab-org/gitlab
  ```

## save_work_item

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605852) in GitLab 19.4.
- labels, add_labels, remove_labels, milestone_id, and milestone parameters [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/622711) in GitLab 19.4.
- description_edits parameter [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/635910) in GitLab 19.6.

This tool is part of the [work_items](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Creates or updates a GitLab work item, such as an issue, task, or epic. Omit work_item_iid
to create a new work item. Provide work_item_iid or a work item URL to update an existing
one. Send only the fields you intend to set, and omit the rest. The tool names
create_work_item and update_work_item are aliases for this tool.
