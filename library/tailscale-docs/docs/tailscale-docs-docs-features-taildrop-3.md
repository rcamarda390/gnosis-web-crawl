---
title: "Taildrop: Example: Transfer Google Photos albums to a personal photos server"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/taildrop.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Taildrop: Example: Transfer Google Photos albums to a personal photos server."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-taildrop.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-taildrop-2.md
---

# Taildrop

> Source: https://tailscale.com/docs/features/taildrop.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Taildrop: Example: Transfer Google Photos albums to a personal photos server.

## Example: Transfer Google Photos albums to a personal photos server

If you're looking to transfer your photos out of Google Photos and to a personal media server, Taildrop may be able to help you out. The steps below describe how to move an album from Google Photos to a remote personal machine.

Steps:

1. From your computer's browser, go to the Google Photos website and select an album.

2. In the top right corner, select the rightmost menu item and choose Download all.

Example of a Google Photos album. The rightmost menu is open and 'Download all' is selected.

3. This will download a zip file of the album to your computer. If this computer is the end destination that you want your photos on, you can stop here, no need to Taildrop.

4. But if you want to transfer your photos to a remote device (maybe a device you've dedicated as a media server), you can right-click on the zip file and choose to share with Taildrop.

Context menu for a zip file of album photos. The 'Share' menu option is selected and opening a second menu. Tailscale is selected in the second menu.

5. From the Taildrop modal, select your media server and the zip file will be transferred to that device.

The modal window with a list of devices. The selected device has a progress bar to indicate the transfer is in progress.

The modal window with a list of devices. The selected device has a checkmark to indicate the transfer is complete.

6. After the transfer completes, you can delete the zip file from your original device.

[ar-enable-taildrop-for-your-network]: #enable-taildrop-for-your-network

[docs-cli-file]: /docs/reference/tailscale-cli#file

[docs-cli-status]: /docs/reference/tailscale-cli#status

[docs-cli]: /docs/reference/tailscale-cli

[docs-installation]: /docs/install

[docs-taildrop-nas]: /docs/features/taildrop/how-to/set-up-taildrop-with-nas
