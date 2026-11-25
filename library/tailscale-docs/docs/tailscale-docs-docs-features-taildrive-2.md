---
title: "Taildrive: Enable Taildrive in the policy file (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/taildrive.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Taildrive: Enable Taildrive in the policy file (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-taildrive.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-taildrive-3.md
---

# Taildrive

> Source: https://tailscale.com/docs/features/taildrive.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Taildrive: Enable Taildrive in the policy file (cont. 1).

## Enable Taildrive in the policy file (cont. 1)

You may also choose to allow members to read and write to their own shared directories from any of their devices. A policy to allow this would look like this:

```json
"grants": [
  {
    "src": ["autogroup:member"],
    "dst": ["autogroup:self"],
    "app": {
      "tailscale.com/cap/drive": [{
        "shares": ["*"],
        "access": "rw"
      }]
    }
  }
]
```

\[Missing snippet: visual\_policy\_editor.mdx]

You can also limit write access or even define permissions for accessing specific shares. The following policy lets all tailnet members read files from the company-docs share with the tag fileserver, but does not grant access to any other shared directories besides company-docs and does not allow write access:

```json
"grants": [
  {
    "src": ["autogroup:member"],
    "dst": ["tag:fileserver"],
    "app": {
      "tailscale.com/cap/drive": [{
        "shares": ["company-docs"],
        "access": "ro"
      }]
    }
  }
]
```

\[Missing snippet: visual\_policy\_editor.mdx]

Now that you've configured permissions, you can share your folders.

## Sharing and accessing folders with Taildrive

#### macOS

> Note:
>
> Tailscale must be running to access Taildrive shares at 100.100.100.100:8080.

## Share directories with Taildrive

On macOS, open Settings then File Sharing in the Tailscale client to manage Taildrive sharing. Because Taildrive is in alpha, the Tailscale client hides the File Sharing option by default. To show it, run one of the following commands in a terminal.

For applications installed from the App store:

```shell
defaults write io.tailscale.ipn.macos FileSharingConfiguration -string show
```

For applications downloaded from tailscale.com:

```shell
defaults write /Users/$(whoami)/Library/Preferences/io.tailscale.ipn.macsys.plist FileSharingConfiguration show
```

If the Tailscale application is already running, close and reopen it to pick up the new setting.

Once you've enabled the Taildrive settings in the terminal, you will find a File Sharing tab on the Settings screen.

Select Choose Shared Folders to start managing your shared folders.

To add a new share, select the + (plus) button. Once you select a folder, the share will be automatically named after the selected folder.

You can rename the share by double selecting its name in the list.

To remove a share, select it in the list and select the − (minus) button.

## Access directories shared with Taildrive

You can access Taildrive shares by connecting to the Taildrive server at 100.100.100.100:8080.

1. Open Finder, then select Go from the app menu. Choose Connect to Server. Alternatively, with Finder open, you can use the keyboard shortcut COMMAND+K.
2. In the Server address field, enter http://100.100.100.100:8080
   You can add this address to your favorites by selecting the + icon below the Favorite Servers table.
3. When the Unsecured Connection prompt appears, select Continue. While the connection takes place over HTTP, it is still encrypted in Tailscale's WireGuard tunnels, so your connection is still secure.
4. Choose Guest in the Connect As: menu and select Connect.

macOS will connect to the Taildrive WebDAV server and show a Finder window with your tailnet DNS name as a folder. Inside that folder, Taildrive will load a folder for each device in your tailnet, and any shares that are active on the devices will appear within those folders.

#### Windows

> Note:
>
> Tailscale must be running to access Taildrive shares at 100.100.100.100:8080.
