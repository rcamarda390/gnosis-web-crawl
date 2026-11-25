---
title: "Manage AI settings in enterprise environments: Keep Local harness as default"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage AI settings in enterprise environments: Keep Local harness as default."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-7.md
---

# Manage AI settings in enterprise environments

> Source: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage AI settings in enterprise environments: Keep Local harness as default.

## Keep Local harness as default

feature(local-harness)

> [!IMPORTANT]
> The Local harness is deprecated and will be removed by February 2027, together with vscode.temporaryDefaultToLocalHarness. Use this setting only as a temporary transition measure. Follow the [Copilot harness rollout and verification steps](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot.md) to migrate your organization before then.

Starting with VS Code 1.142, organizations can keep the Local harness feature(local-harness) as the default for new agent sessions and prevent automatic selection of the Copilot harness.

Set vscode.temporaryDefaultToLocalHarness to true in your enterprise-managed settings:

```json
{
    "vscode": {
        "temporaryDefaultToLocalHarness": true
    }
}
```

This control suppresses automatic routing to the Copilot harness, including routing triggered by managed sandbox requirements or nonempty deny lists. It does not change explicit, remembered, or current harness choices. It does not override vscode.temporaryAllowLocalHarness: false. Set vscode.temporaryDefaultToLocalHarness to false or remove the key to restore normal harness routing.

> [!WARNING]
> Local does not enforce runtime-only sandbox and permission rules. Those managed rules continue to be enforced in Copilot harness sessions. Review the security impact before you use this temporary control.

## Verify applied managed settings

Run Developer: Policy Diagnostics in VS Code to inspect effective policy values and their sources. For more information, see [Verify policy enforcement](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md).

If the diagnostics show a server-managed source with an unexpected value, check copilot/managed-settings.json, copilot/team-mappings.json, the mapped file under copilot/teams/, and the user's enterprise team memberships. GitHub resolves team overrides before it delivers the server-managed settings to VS Code.

For GitHub-side validation errors or delivery troubleshooting, follow [Validate server-managed settings](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/get-started#validate-server-managed-settings).

## Meet minimum version requirements

The managed-settings service can require a minimum VS Code version before AI features are available. When the installed version does not meet the requirement:

* Chat shows the required and installed versions and provides the appropriate update action.
* The editor window shows a banner even when Chat is closed. Other editor features remain available.
* The Agents window shows a blocking notice with an Open Editor Window action.

If built-in updates are disabled by policy, the notice directs the developer to contact an administrator. AI features become available after the installed version meets the requirement.
