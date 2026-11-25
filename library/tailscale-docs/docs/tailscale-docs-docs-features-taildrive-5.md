---
title: "Taildrive: Share directories with Taildrive (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/taildrive.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Taildrive: Share directories with Taildrive (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-taildrive.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-taildrive-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-taildrive-6.md
---

# Taildrive

> Source: https://tailscale.com/docs/features/taildrive.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Taildrive: Share directories with Taildrive (cont. 1).

## Share directories with Taildrive (cont. 1)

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

These steps will work with any Synology device running DSM 6 or DSM 7. Remember, DSM 6 devices can access shared directories over Taildrive, but cannot share directories themselves.

1. Access the Synology web interface and sign in.

2. Open the File Station application.

3. Select the Tools dropdown from the task bar.

4. Select Remote Connection and then select Connection Setup.

5. Choose WebDAV / WebDAV HTTPS from the list of connection options.

6. Enter 100.100.100.100 in the Hostname or IP field.

7. Enter 8080 in the Port field.

8. Leave the Account Name and Password blank. No credentials are needed, since Taildrive uses your [Tailscale identity][docs-tailscale-identity] to determine your permissions.

9. Ensure Codepage is set to Unicode (UTF-8).

10. Optionally, add a Profile Name. This lets you give a nickname the connection.

11. Select Apply.

Synology will display this connection in the left sidebar of the File Station application, under the WebDAV heading. Selecting the connection will show your tailnet DNS name as a folder. Inside that folder, Taildrive will load a folder for each device in your tailnet, and any shares that are active on the devices will appear within those folders.

[docs-tailscale-identity]: /docs/concepts/tailscale-identity

#### iOS

> Note:
>
> Tailscale must be running to access Taildrive shares at 100.100.100.100:8080.

## Share directories with Taildrive

Sharing folders from iOS is not supported.

## Access directories shared with Taildrive

Taildrive is available as a location in the Files app.

1. Open the Files app, and select Browse on the menu bar at the bottom of the screen.
2. Select Tailscale from the list of locations.
3. The first time you connect, a prompt will appear asking for permission to Turn on "Tailscale". Tap Turn On.

The Files app will display a folder with your tailnet name. Inside that folder, Taildrive will load a folder for each device in your tailnet, and any shares that are active on the devices will appear within those folders.

You can favorite any folder inside of the Tailscale file provider to gain quicker access to it.

Now that you've set up Taildrive on your iOS device, you'll have access to read and write to the shared folders from any app that integrates with the iOS Files app.

#### Android

> Note:
>
> Tailscale must be running to access Taildrive shares at 100.100.100.100:8080.
