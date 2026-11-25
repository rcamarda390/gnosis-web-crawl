---
title: "Taildrive: Share directories with Taildrive"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/taildrive.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Taildrive: Share directories with Taildrive."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-taildrive.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-taildrive-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-taildrive-5.md
---

# Taildrive

> Source: https://tailscale.com/docs/features/taildrive.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Taildrive: Share directories with Taildrive.

## Share directories with Taildrive

Using the Tailscale command-line interface (CLI), run the following command to share a directory using Taildrive. Replace <share-name> and <path> with your own values.

```shell
tailscale drive share <share-name> <path>
```

* share-name: A name for the share that will be used in the Taildrive path. It does not need to be identical to the directory name. Share names may only contain the lowercase letters a-z, underscores _, parentheses (), or spaces. Leading and trailing spaces are omitted. Lowercase letters are required to avoid problems with clients that don't support case-sensitive filenames.
* path: The file system path to the directory that you will share.

#### Rename Taildrive shares

To rename a Taildrive share, run the following command. Replace <old-share-name> with the current name of the share, and <new-share-name> with its intended new name.

```shell
tailscale drive rename <old-share-name> <new-share-name>
```

After you rename the share, users with the sufficient access can immediately access the share by using the new name.

#### Delete Taildrive shares

To delete an existing Taildrive share, run the following command. Replace <share-name> with the name of the share to delete.

```shell
tailscale drive unshare <share-name>
```

#### List existing Taildrive shares

To list all existing Taildrive shares that are shared from a device, run the following CLI command on that device:

```shell
tailscale drive list
```

The command displays a list showing the shared directories on the device, along with their share names and the local user whose permissions were used to share the folder.

For example:

```shell
name      path                      as
------    ----------------------    ----
nas       /media/data-A/nas-data    root
docs      /pi/docs                  root
backup    /pi/system-backups        root
```

## Access directories shared with Taildrive

You can access Taildrive shares by mounting the Taildrive server at 100.100.100.100:8080 with [davfs2][xt-davfs2].

For example:

```shell
# sudo mount -t davfs http://100.100.100.100:8080 /mount/tailscale
```

[xt-davfs2]: https://wiki.archlinux.org/title/Davfs2

#### Synology

> Note:
>
> Tailscale must be running to access Taildrive shares at 100.100.100.100:8080.

## Share directories with Taildrive

> Note:
>
> Taildrive sharing is not compatible with DSM 6. You must use DSM 7 on your Synology NAS to share directories. Any version of DSM can view shared Taildrive directories.

Before you can use the tailscale drive share command to share a directory on a Synology NAS, you must give Tailscale permission to read and write inside your Synology volume. Additionally, you need to [enable Terminal access][xt-synology-terminal] for your Synology NAS to run Tailscale commands at the command line.

To share directories from a Synology device running DSM 7, you need to edit the permissions of the top-level Shared Folder in your volume.

1. Access the Synology web interface and sign in.
2. Open the Control Panel.
3. Select Shared Folder under the File Sharing section.
4. Select the Shared Folder that you wish to be able to share with Taildrive.
5. Select Edit in the Control Panel task bar.
6. Select the Permissions tab.
7. Select System internal user from the dropdown menu.
8. Find tailscale in the table.
9. Check the Read/Write box in that row.
10. Select Save.
11. Repeat these steps for any other Shared Folders in your Synology volumes that you want to use with Taildrive.

This lets you share any sub-directory of that shared folder with your tailnet by Taildrive.

[xt-synology-terminal]: https://kb.synology.com/en-global/DSM/help/DSM/AdminCenter/system_terminal?version=7

Using the Tailscale command-line interface (CLI), run the following command to share a directory using Taildrive. Replace <share-name> and <path> with your own values.

```shell
tailscale drive share <share-name> <path>
```
