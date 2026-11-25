---
title: "Manage AI settings in enterprise environments: Set managed model defaults"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage AI settings in enterprise environments: Set managed model defaults."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-5.md
---

# Manage AI settings in enterprise environments

> Source: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage AI settings in enterprise environments: Set managed model defaults.

## Set managed model defaults

Give developers a consistent starting model without preventing them from choosing another model for an individual task. Set the top-level model managed setting to auto or an available model ID.

For Copilot harness sessions, use fusionTier to set the starting Auto or Fusion tier:

| Value | Starting tier |
|-------|---------------|
| "standard" | Fusion Standard, or Auto Balance when Fusion is unavailable. |
| "high" | Fusion High when available, otherwise Auto Intelligence. |
| "max" | Fusion Max when available. If it isn't available, the runtime default remains in effect. |
| "unmanaged" | No managed tier selection. The legacy autoTier setting is also ignored. |

For example, add the following values to your enterprise-managed settings:

```json
{
    "model": "auto",
    "fusionTier": "high"
}
```

This example starts new conversations on Fusion High when [Copilot Fusion](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) is available to the account. Otherwise, it uses Auto Intelligence. A managed model value of "fusion" is also accepted as "auto"; it doesn't enable Fusion or grant access to an unavailable tier.

fusionTier takes precedence over the legacy autoTier setting. It applies to the Copilot harness, not Local sessions.

Managed model defaults take precedence over saved personal preferences for new conversations in both the editor and the Agents window. Developers can still change the model or tier within a conversation, and existing conversations keep their selections. Removing a managed default lets new conversations use saved personal preferences again.

To verify the model default, check Org default in the model picker and the briefcase indicator for setting(chat.defaultModel) in Settings. See [Organization-managed model defaults](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md).

## Claude and Codex availability

By default, the Claude and Codex harness integrations in VS Code are disabled while Copilot enterprise-managed settings apply. This includes settings delivered through server-managed, MDM-managed, or file-based deployments.

The Copilot runtime enforces these settings, but the Claude and Codex harnesses cannot enforce them.

This restriction does not delete existing Claude or Codex sessions.

Without a vscode.allowedHarnesses exception, the restriction depends on the presence of managed settings, not only on whether a particular restriction is enabled. For example:

* Managed permission settings, such as permissions.disableBypassPermissionsMode, permissions.allow, permissions.ask, or permissions.deny, disable the harnesses. An empty rule list still counts as a managed setting.
* Managed sandbox.enabled disables the harnesses even when its value is false.
* Other enterprise-managed controls, such as plugin or telemetry settings, can also disable the harnesses.

Starting with VS Code 1.147, you can permit one or both harnesses by listing them in vscode.allowedHarnesses in enterprise-managed settings:

```json
{
    "vscode": {
        "allowedHarnesses": ["claude", "codex"]
    }
}
```

* Use the lowercase IDs claude and codex. Other entries are ignored.
* The list permits only the harnesses it names. An empty list, [], blocks both.
* If you omit vscode.allowedHarnesses, managed settings continue to disable both harnesses.

Configure this key through file-based or native MDM-managed settings. Server-managed settings don't yet support it.

> [!WARNING]
> Permitting a harness does not make it enforce your enterprise-managed settings. Claude and Codex sessions run without Copilot's managed permission, sandbox, MCP, and plugin controls. Review your organization's requirements before permitting these harnesses.
