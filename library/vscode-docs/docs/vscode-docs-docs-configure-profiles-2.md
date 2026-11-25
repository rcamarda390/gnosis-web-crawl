---
title: "Profiles in Visual Studio Code: Folder & workspace associations"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/profiles.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Profiles in Visual Studio Code: Folder & workspace associations."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles-3.md
---

# Profiles in Visual Studio Code

> Source: https://code.visualstudio.com/docs/configure/profiles.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Profiles in Visual Studio Code: Folder & workspace associations.

## Folder & workspace associations

When you create or select a profile, it is associated with the current folder or workspace. Whenever you open that folder, the workspace's profile becomes active. If you open another folder, the profile changes to that of the other folder, if one was already set.

You can view the list of folders that are associated with a profile in the Folders & Workspaces section of the Profiles editor.

Folders & Workspaces section

## Switch profiles

You can quickly switch between profiles with the Profiles: Switch Profile command in the Command Palette, which presents a dropdown listing your available profiles.

You can also switch profiles from the Profiles editor by selecting the Use this Profile for Current Window button next to the profile you want to switch to.

Switch profile from the Profiles editor

## Edit a profile

You can edit the name, icon, and other configurations of an existing profile in the Profiles editor.

## Delete a profile

You can delete a profile from the Profiles editor by selecting the Delete Profile button in the overflow actions of the profile you want to delete.

Delete profile from the Profiles editor

You can also delete a profile via the Delete Profile command. The Delete Profile dropdown lets you select which profile(s) to delete.

## Open a new window with a profile

You can choose a profile to use when you open a new VS Code window by using Use for New Windows option that is available in the Profile Content view in the Profiles editor.

Configure custom profile for new window

You can directly open a new VS Code window for a specific profile by using the File > New Window with Profile menu, and selecting the profile you want to use.

## Apply a setting to all profiles

To apply a setting across all your profiles, use the Apply Setting to all Profiles action in the Settings editor.

Apply setting to all Profiles

Updates to this setting from within any of your profiles are also applied to all other profiles. You can always revert this behavior by unchecking the Apply Setting to all Profiles action.

## Apply an extension to all profiles

To apply an extension across all your profiles, select the Apply Extension to all Profiles action in the Extensions view.

Apply an extension to all Profiles

This makes this extension available in all your profiles. You can always revert this behavior by unchecking the Apply Extension to all Profiles action.

## Synchronize profiles across machines

You can use [Settings Sync](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-sync.md) to move your profiles across various machines. With Setting Sync enabled and Profiles checked in the Settings Sync: Configure drop down, all your profiles are available on the synced machines.

Settings Sync data drop down with Profiles checked

> Note: VS Code does not synchronize your extensions to or from a [remote](by-subject/vscode-docs/docs/vscode-docs-docs-remote-remote-overview.md) window, such as when you're connected to SSH, a development container (devcontainer), or WSL.
