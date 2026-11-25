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
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-taildrive-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-taildrive-4.md
---

# Taildrive

> Source: https://tailscale.com/docs/features/taildrive.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Taildrive: Share directories with Taildrive.

## Share directories with Taildrive

To use Taildrive on Windows, you use the Tailscale command-line interface (CLI).

Open a new PowerShell window and run the following command to share a directory using Taildrive. Replace <share-name> and <path> with the correct values.

```shell
tailscale drive share <share-name> <path>
```

* share-name: A name for the share that will be used in the Taildrive path. It does not need to be identical to the directory name. Share names must only contain the lowercase letters a-z, underscores _, parentheses (), or spaces. Leading and trailing spaces are omitted. Lowercase letters are required to avoid problems with clients that don't support case-sensitive filenames.
* path: The file system path to the directory that you will share.

#### Rename Taildrive shares

To rename a Taildrive share, run the following command. Replace <old-share-name> with the current name of the share and <new-share-name> with its intended new name.

```shell
tailscale drive rename <old-share-name> <new-share-name>
```

After you rename the share, users with sufficient permission can immediately access the share using the new name.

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

```shell
name      path                      as
------    ----------------------    ----
Music     C:\Users\Amelie\Music
Video     C:\Users\Amelie\Video
```

The as column will be blank on Windows.

## Access directories shared with Taildrive

You can access Taildrive shares by connecting to the Taildrive server at 100.100.100.100:8080.

1. Open File Explorer, then right-click on This PC in the left sidebar and select Map network drive

2. Select the Drive letter and the Folder that you want to map your Taildrive shares to on your local machine.

3. Select the Reconnect at sign-in (optional) and Connect using different credentials checkboxes.

4. Select Connect to a Web site that you can use to store your documents and pictures.

5. Select Next.

6. Select Choose a custom network location and then select Next.

7. In the Internet or network address field, enter http://100.100.100.100:8080 and then select Next.

8. Leave the Username and Password field blank in the pop-up box, and select Ok.

9. Select the Next button, and then the Finish button.

Your Taildrive directory will appear as a mapped drive in Windows File Explorer, and will contain a folder with your tailnet name. Inside that folder, Taildrive will load a folder for each device in your tailnet, and any shares that are active on the devices will appear within those folders.

By default, Windows limits WebDAV files to 50MB. This can be changed by editing the registry key:

1. Open the Windows Run dialog by using the keyboard shortcut WINDOWS+R.
2. In the dialogue box, type Regedit and select Ok.
3. Locate the registry key at HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\WebClient\Parameters, under the entry FileSizeLimitInBytes.
4. Change the value to 4294967295, which is 4GB. This is the maximum allowed value.

#### Linux

> Note:
>
> Tailscale must be running to access Taildrive shares at 100.100.100.100:8080.
