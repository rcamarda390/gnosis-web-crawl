---
title: "Manage updates in enterprise environments"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/updates.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage updates in enterprise environments."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-updates-2.md
---

# Manage updates in enterprise environments

> Source: https://code.visualstudio.com/docs/enterprise/updates.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage updates in enterprise environments.

VS Code releases weekly updates with new features, bug fixes, and security patches. Organizations can centrally manage how VS Code updates are handled across their development teams.

This article covers how IT admins can configure automatic updates through [enterprise policies](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md).

## Update policy

VS Code provides the UpdateMode policy for controlling its built-in application updater. This policy controls the setting(update.mode) setting.

It does not prevent updates deployed by other software-management tools or control extension updates:

| Update mechanism | Where to manage it |
|------------------|--------------------|
| Built-in application updater | Use UpdateMode and the modes below. |
| Linux package manager or Snap | Configure servicing through your package-management tools. Snap updates automatically unless you manage its refresh behavior separately. See [Linux installation and updates](by-subject/vscode-docs/docs/vscode-docs-docs-setup-linux.md). |
| Organization software deployment | Select and distribute approved builds through your deployment tools. UpdateMode does not block an external installer. |
| Extension updates | Manage extension servicing separately. See [extension auto-update](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md) and its enterprise policies. |

Learn how to [deploy policies](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md) to your organization's devices.

## Update mode options

The UpdateMode policy accepts the following values:

| Value     | Description                                                                 |
|-----------|-----------------------------------------------------------------------------|
| default | Automatic checking for updates is enabled and runs in the background        |
| start   | Check for updates only when VS Code starts                                  |
| manual  | Automatic checking is disabled; users can manually check for updates        |
| none    | The built-in application updater is disabled, including manual checks       |

## Disable automatic updates

To turn off the built-in application updater, including automatic and manual update checks, set the UpdateMode policy to none:

Policy value:

```text
none
```

For installations that use the built-in updater, users cannot update VS Code through the application while this policy is set. You must distribute updates through your software deployment tools.

## Enable manual updates only

To allow users to check for updates manually while disabling automatic background checks, set the UpdateMode policy to manual:

Policy value:

```text
manual
```

For installations that use the built-in updater, users can check for updates from Help > Check for Updates on Windows and Linux, or Code > Check for Updates on macOS.

## Check for updates at startup only

To check for updates only when VS Code starts, without background checking, set the UpdateMode policy to start:

Policy value:

```text
start
```

## Verify and service managed installations

Before deploying a configuration broadly:

1. Select an approved build for each target platform and installation type. Use the [version-specific download links](https://code.visualstudio.com/docs/supporting/faq.md#previous-release-versions) when your deployment requires a particular version.

1. Deploy the build and update policy to a test group.

1. Run Developer: Policy Diagnostics and confirm the effective UpdateMode value and source. For installations with the built-in updater, verify that update checks behave as intended. Validate package-manager and extension update controls separately.

1. Confirm the [installed version](https://code.visualstudio.com/docs/supporting/faq.md#how-do-i-find-my-current-vs-code-version), test representative development workflows, and expand the deployment only after those checks pass.

Keep a process for distributing security and maintenance updates when the application's updater is disabled. If Copilot enterprise-managed settings require a newer client, AI features can remain unavailable until you deploy a version that meets the [minimum version requirement](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).
