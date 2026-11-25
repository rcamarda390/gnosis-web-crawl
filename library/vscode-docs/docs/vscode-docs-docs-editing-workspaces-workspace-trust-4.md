---
title: "Workspace Trust: Trusting a workspace"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/workspaces/workspace-trust.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Workspace Trust: Trusting a workspace."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust-5.md
---

# Workspace Trust

> Source: https://code.visualstudio.com/docs/editing/workspaces/workspace-trust.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Workspace Trust: Trusting a workspace.

## Trusting a workspace

If you trust the authors and maintainers of a project, you can trust the project's folder on your local machine. For example, it is usually safe to trust repositories from well-known GitHub organizations such as github.com/microsoft or github.com/docker.

When you open a new folder, it opens in Restricted Mode with a trust banner. Use the banner or the Workspace Trust editor to trust the folder and its subfolders when you're ready.

Workspace Trust Restricted Mode banner

You can also bring up the Workspace Trust editor and quickly toggle a folder's trusted state by selecting the Trust button.

Workspace Trust editor Trust button

There are several ways to bring up the Workspace Trust editor dialog.

When in Restricted Mode:

* Restricted Mode banner Manage link
* Restricted Mode Status Bar item

You can also at any time use:

* Workspaces: Manage Workspace Trust command from the Command Palette (kb(workbench.action.showCommands))

> [!IMPORTANT]
> Workspace trust is shared between your VS Code window and the [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md). If the workspace is untrusted in VS Code, it is also untrusted in the Agents window, and agents will not run in either place. You can manage workspace trust from either surface, and the trust state is shared across both.

## Selecting folders

When you trust a folder, it is added to the Trusted Folders & Workspaces list that is displayed in the Workspace Trust editor.

Workspace Trust editor Trusted Folders and Workspaces list

You can manually add, edit, and remove folders from this list to enable or disable workspace trust. The active folder is highlighted in bold in this list.

### Selecting a parent folder

You can also trust a parent folder, which applies trust to the parent folder and all its subfolders. To trust a parent folder, add its path to the Trusted Folders & Workspaces list in the Workspace Trust editor.

Trusting the parent folder can be helpful if you have many folders with trusted content co-located under one folder.

When you open a subfolder under a trusted parent, you won't see the usual Don't Trust button to put you back in Restricted Mode. Instead, there is text mentioning that your folder is trusted due to another folder.

### Folder configurations

When you trust a parent folder, all subfolders are trusted, which enables you to control Workspace Trust via a repository's location on disk.

For example, you could put all trusted repos under a "TrustedRepos" parent folder, and unfamiliar repos under another parent folder, such as "ForEvaluation". You would trust the "TrustedRepos" folder, and selectively trust folders under "ForEvaluation".

```text
├── TrustedRepos - Clone trusted repositories under this parent folder
└── ForEvaluation - Clone experimental or unfamiliar repositories under this parent folder
```

You can also group and set trust on your repositories by grouping them under organization-specific parent folders.

```text
├── github/microsoft - Clone a specific organization's repositories under this parent folder
├── github/{myforks} - Place your forked repositories under this parent folder
└── local - Local un-published repositories
```
