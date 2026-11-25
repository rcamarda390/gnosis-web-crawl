---
title: "Understand agent customization: Model-driven vs. deterministic behavior"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/customization.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand agent customization: Model-driven vs. deterministic behavior."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-customization.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-customization-3.md
---

# Understand agent customization

> Source: https://code.visualstudio.com/docs/agents/concepts/customization.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand agent customization: Model-driven vs. deterministic behavior.

## Model-driven vs. deterministic behavior

Model-driven behavior depends on the model interpreting and following guidance. Even when guidance is loaded into context, the model can misunderstand, partially follow, or ignore it. Instructions are not enforcement.

Deterministic behavior is triggered or enforced by harness code, rather than relying on the model to comply. The distinction depends on which part of a customization you use:

| Customization | How behavior is controlled |
|---------------|----------------------------|
| Instructions and skills | Model-driven guidance. Loading instructions or invoking a skill doesn't guarantee that the model follows every rule, completes every step, or runs a bundled script. |
| Custom agents | Mixed. Role instructions are model-driven. Supported tool restrictions are applied by the harness, subject to [harness compatibility](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md). |
| Tools and integrations | Model-driven invocation. The model chooses whether to call a tool and supplies its arguments. If permitted, the tool executes its implementation. |
| Hooks | Deterministic triggering. The harness runs the hook when its configured event occurs and its execution conditions are met, without the model requesting it. |
| Plugins | Each bundled component keeps its own behavior. Packaging guidance in a plugin doesn't make it enforced. |

For example, an instruction to 'run the formatter after editing' can be ignored. A configured post-edit hook triggers the formatter without relying on the model to remember that instruction.

Deterministic triggering doesn't guarantee success or identical results. Hook execution still depends on discovery, enablement, trust, filters, timeouts, and error handling. Review actual tool and hook activity rather than relying only on the model's response.

Neither instructions nor hooks alone establish a security boundary.

## Customization scope

Customization scope describes where a customization is defined or installed and how it is shared. A session can combine personal preferences, project-specific guidance, and organization-wide workflows. Scope alone doesn't determine whether a customization reaches the session or is used for a particular request.

## Personal and shared customizations

The same customization type can exist at different scopes, depending on harness support:

* User: defined in a user's configuration and available across workspaces that use it.

* Workspace or repository: stored with the project and shared with contributors through source control.

* Organization: managed centrally and made available across repositories, where supported.

Applicable customizations are additive: personal, project, and organization guidance can apply together. They can also conflict, for example if they require different test frameworks. There is no universal override order across harnesses and customization types.

Repository customizations can be shared and versioned with the project. Personal customizations are stored separately from that project.

Company-shared plugins and file-based skills still need to be installed or placed in a supported location for the selected harness.

Through managed policies, an organization can enforce limits on tools, MCP servers, and approvals. Customizations can't override those limits. See [enterprise AI controls](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).
