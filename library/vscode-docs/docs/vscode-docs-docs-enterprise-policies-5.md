---
title: "Centrally manage VS Code settings with policies: Verify policy enforcement"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/policies.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Centrally manage VS Code settings with policies: Verify policy enforcement."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies-6.md
---

# Centrally manage VS Code settings with policies

> Source: https://code.visualstudio.com/docs/enterprise/policies.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Centrally manage VS Code settings with policies: Verify policy enforcement.

## Verify policy enforcement

After you deploy enterprise policies to a device, use Developer: Policy Diagnostics to inspect the policies received by VS Code and their effective values. The command opens a new untitled Markdown document with a report of the current policy state on the device. It works the same way on Windows, macOS, and Linux.

The report includes the following sections:

* System Information: VS Code product name, version, and commit, useful for matching the report to a specific build.
* Account Information: details of the default account that is signed in, including the raw account-level policy data returned by the account provider.
* Account Policy Gate: state of the [approved GitHub organizations gate](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) that controls AI features. Possible states are inactive, satisfied, and restricted. When the state is restricted, the report also lists a reason such as noAccount, wrongProvider, orgNotApproved, or policyNotResolved.
* Policy-Controlled Settings: two tables that list the policy state for each registered setting:
    * Applied Policy: settings that are currently overridden by a policy, with the setting key, policy name, policy source, default value, current value, and the value enforced by the policy.
    * Non-applied Policy: registered policies that are not currently being enforced. Use this table to detect deployment errors, such as a misspelled key or a policy file that is not being read.
* Authentication Information: registered authentication providers, sessions, accounts, and the extensions that have access to each account.

> [!CAUTION]
> The report can contain sensitive information such as account identifiers, session details, and the list of extensions with access to each account. Review the contents before you share the report.

## Verify policy enforcement (cont. 1)

> [!TIP]
> If the Account Policy Gate state is restricted with the reason policyNotResolved, run the Developer: Sync Account Policy command to force a refresh of the account-side policy data, then regenerate the report.

If a policy is missing or has an unexpected value, [check delivery and precedence](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-troubleshooting.md). If the reported value is correct but the behavior differs, [check enforcement scope](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-troubleshooting.md). The report alone does not prove that a restriction applies to every workflow or agent harness.

## VS Code enterprise policy reference

The following table lists all available enterprise policies in VS Code.

For deployment values and examples, use the [extension](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-extensions.md), [AI](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), [telemetry](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-telemetry.md), and [update](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-updates.md) guides. AI policy behavior can differ by harness; review the [device-policy limitations](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) before relying on a control.
