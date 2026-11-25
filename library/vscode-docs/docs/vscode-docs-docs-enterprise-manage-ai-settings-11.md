---
title: "Manage AI settings in enterprise environments: Configure agent tool approvals"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage AI settings in enterprise environments: Configure agent tool approvals."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-10.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-12.md
---

# Manage AI settings in enterprise environments

> Source: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage AI settings in enterprise environments: Configure agent tool approvals.

## Configure agent tool approvals

Use Copilot enterprise-managed settings to control session permission levels and shell permission rules. Use VS Code device policies for editor-specific approval controls.

#### Manage permission levels

For Copilot harness sessions, use enterprise-managed settings to control which permission levels developers can select and the initial level for new sessions.

| Managed setting | Effect in VS Code |
|-----------------|------------------------------------------------------------------|
| permissions.disableBypassPermissionsMode | Set to "disable" to disable Allow all in the permissions picker. |
| permissions.disableAssistedPermissionsMode | Set to true to disable Assisted permissions in the permissions picker. |
| permissions.defaultMode | Sets the initial permission level. Supported values are "manual", "assisted", and "allow-all". |

For example, start sessions with Assisted permissions when available, while preventing Allow all:

```json
{
    "permissions": {
        "disableBypassPermissionsMode": "disable",
        "disableAssistedPermissionsMode": false,
        "defaultMode": "assisted"
    }
}
```

If the configured default is unavailable, new sessions use Manual permissions. Setting a default doesn't prevent developers from switching to another permission level that the organization allows.

In both the editor and the Agents window, supported permission levels restricted by policy remain visible but disabled. The picker shows Disabled by policy with a briefcase icon and an explanation. Unsupported permission levels aren't shown.

These managed settings control [session permission levels](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md). The ChatToolsAutoApprove device policy controls global auto-approval separately. Refer to the [enterprise-managed settings reference](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings) for configuration and deployment details.

#### Define managed shell permission rules

## Configure agent tool approvals (cont. 1)

For Copilot harness sessions, use regular expressions in enterprise-managed shell permission rules to match command alternatives or word boundaries with a single rule. Shell(...), Bash(...), and PowerShell(...) rules accept JavaScript regular expressions written as /pattern/flags in permissions.deny, permissions.ask, and permissions.allow.

For example, require approval for commands that start with git push or git pull:

```json
{
    "permissions": {
        "ask": ["Shell(/^git\\s+(push|pull)\\b/)"]
    }
}
```

Escape backslashes in JSON strings, as shown by \\s and \\b in this example.

#### Disable global auto-approval

Set ChatToolsAutoApprove to false to prevent developers from enabling global auto-approval. While this policy is set, tool confirmations offer only one-time approval, and tool approvals that developers saved earlier aren't applied.

> [!CAUTION]
> Global auto-approval bypasses security prompts for tool invocations. Disable it unless your threat model explicitly supports this behavior.

#### Limit automatic approval for specific tools

Use ChatToolsEligibleForAutoApproval to configure tool approval eligibility. This policy controls setting(chat.tools.eligibleForAutoApproval), but its enforcement differs by harness:

* For Local harness feature(local-harness) sessions, setting a tool to false requires manual approval for that tool and removes its auto-approval option.

* For Copilot harness sessions, a tool marked false removes Allow all from the permissions picker for the whole session. It does not require confirmation for each call to that tool. Assisted permissions and saved session approvals can still approve it.

For Copilot session-level restrictions, use managed permission levels. Verify the actual approval behavior in the intended harness. A policy value in diagnostics alone does not demonstrate per-call confirmation.

#### Configure terminal auto-approval
