---
title: "Settings Sync: Resolve conflicts"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/settings-sync.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Settings Sync: Resolve conflicts."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-sync.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-sync-3.md
---

# Settings Sync

> Source: https://code.visualstudio.com/docs/configure/settings-sync.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Settings Sync: Resolve conflicts.

## Resolve conflicts

Conflicts can occur when you first turn on Settings Sync on a device or when you change data while a device is offline. Synchronization pauses until you resolve the conflicts.

The available actions depend on whether you are turning on sync or resolving a later conflict:

* Accept Local or Replace Remote uses your local data and overwrites the data in the cloud.
* Accept Remote or Replace Local uses the data in the cloud and overwrites your local data.
* Show Conflicts opens a diff editor where you can compare the local and remote data. Edit the merge result, and then select Complete Merge.

## Switch accounts

To synchronize your data with a different account, run the Settings Sync: Turn Off command, and then turn on Settings Sync with the other account.

## Synchronize Stable and Insiders

By default, the VS Code Stable and [Insiders](https://code.visualstudio.com/insiders) builds use separate Settings Sync services and do not share data. To share data between the builds, select the Stable sync service when you turn on Settings Sync in VS Code Insiders.

Screenshot showing the sync service options in VS Code Insiders.

> [!NOTE]
> Synchronizing Stable and Insiders can cause data incompatibility because Insiders is newer than Stable. If this occurs, Settings Sync turns off automatically in Stable. Update Stable to a compatible version before you turn on sync again.

## Restore synced data

VS Code stores local and remote backups of your preferences. You can use these backups to restore an earlier version of your data.

Screenshot showing remote backup versions in the Settings Sync view.

Run the Settings Sync: Show Synced Data command to view remote backups. To view local backups in the same view, open the Views submenu from the Settings Sync view overflow menu, and then select Sync Activity (Local).

Screenshot showing the Sync Activity (Local) option in the Views submenu.

To access local backups on disk, run the Settings Sync: Open Local Backups Folder command. The folder is organized by data category and contains timestamped versions of your JSON files.

> [!NOTE]
> Local backups are deleted after 30 days. For remote backups, the latest 20 versions of each data category are retained.

## Manage synced machines

VS Code tracks the devices that synchronize your data. Run the Settings Sync: Show Synced Data command, and then expand Synced Machines to view them.

Each device has a default name based on its operating system and whether it runs Stable or Insiders. Use the actions for a device to rename it or turn off Settings Sync remotely.

## Turn off and delete synced data

To stop synchronizing on the current device, select Settings Sync is On > Settings Sync: Turn Off from the Manage gear menu, and then select Turn off.

To turn off synchronization on all your devices and remove your data from the service, select the checkbox labeled Turn off sync on all your devices and clear the data from the cloud. Then select Turn off. If you turn on Settings Sync again, it starts as a first-time setup.

## Resolve data limits

Settings, keyboard shortcuts, and user tasks must each be 100 KB or smaller. You can synchronize up to 20 profiles. If your data exceeds a limit, Settings Sync reports an error and disables an affected category that was already synchronizing. Reduce the file size or number of profiles. Then turn on Settings Sync again, or run the Settings Sync: Configure... command to enable the affected category.
