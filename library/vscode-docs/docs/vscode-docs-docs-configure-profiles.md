---
title: "Profiles in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/profiles.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Profiles in Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles-2.md
---

# Profiles in Visual Studio Code

> Source: https://code.visualstudio.com/docs/configure/profiles.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Profiles in Visual Studio Code.

Visual Studio Code has hundreds of [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md), thousands of [extensions](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md), and innumerable ways to adjust the UI layout to customize the editor. VS Code Profiles let you create sets of customizations and quickly switch between them or share them with others. This topic explains how to create, modify, export, and import profiles by using the Profiles editor.

## Access the Profiles editor

The Profiles editor enables you to create and manage your profiles in VS Code from a single place. The Profiles editor opens by default in a [modal overlay](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md) on top of the editor area.

Screenshot that shows the Profiles editor.

You can access the Profiles editor in either of the following ways:

* From the File > Preferences > Profiles menu item

Profiles editor Menu Item

* From the Manage gear button in the bottom of the Activity Bar.

Profiles editor via the Manage button in the Activity bar

## Create a Profile

VS Code treats your current configuration as the Default Profile. As you modify settings, install extensions, or change UI layout by moving views, these customizations are tracked in the Default Profile.

To create a new profile, open the Profiles editor and select the New Profile button. This opens the New Profile form, where you can enter a profile name, choose an icon, and configure the contents that are included in the new profile.

Create Profile

You can choose to either create a new profile by copying the contents from a Profile Template or from an existing profile, or to create an Empty Profile. An Empty Profile includes no user customizations, such as settings, extensions, snippets, etcetera.

Copy from options

You can limit the new profile to only include a subset of configurations (settings, keyboard shortcuts, MCP servers, snippets, tasks and extensions) and use the rest of the configurations from the Default Profile. For example, you can create a profile with all configurations, except for keyboard shortcuts, and VS Code will apply the keyboard shortcuts from the Default Profile when this profile is active.

You can browse the contents of the template or profile you are copying from in the Contents section. There is an Open button next to each section that you can select to see its contents.

Configure, browse and preview profile

Preview the new profile before creating it by selecting the Preview button. This opens a new VS Code window with the new profile applied to it. Once you are happy with the preview, you can select the Create button to create the new profile.

## Check the current profile

You can find the profile that is currently in use by the VS Code window in several places in the VS Code UI:

* In the VS Code title bar

* In the hover text when you hover over the Manage button in the Activity Bar

    If you have configured an icon for the profile, this icon is used as the Manage button in the Activity Bar. Notice in the following screenshot that the Manage button now has a microphone icon, indicating that a profile is active.

Manage gear displaying icon to indicate that the user's profile is active

    If you have not configured an icon, then the Manage gear button displays a badge with the first two letters of the active profile so you can quickly check which profile you are running.

Manage gear displaying 'DA' to indicate that the user's 'Data Science' profile is active

* In the Profiles editor

Showing current profile in the Profiles editor

> Note: If you are using the Default Profile, no profile name is displayed.

## Configure a profile

You can configure a profile just as you would change any VS Code configuration. You can install/uninstall/disable extensions, change settings, and adjust the editor's UI layout (for example, moving and hiding views). As you apply these changes, they are then stored in your currently active profile.
