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
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-taildrive-5.md
---

# Taildrive

> Source: https://tailscale.com/docs/features/taildrive.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Taildrive: Share directories with Taildrive.

## Share directories with Taildrive

Sharing folders from Android is not supported.

## Access directories shared with Taildrive

To access Taildrive, you will need a WebDAV compatible file browser app from the [Play Store][xt-play-store].

> Note:
>
> Some WebDAV explorers only work with https URLs, but Taildrive only works on http.

If your file browser requires a username/password for WebDAV connections, you may enter any username and password you like.

#### Material Files

[Material Files][xt-material-files] is a free and [open source][xt-gh-material-files] file browser that works with Taildrive.

To access Taildrive from Material Files, follow these steps:

1. Tap on the top-left hamburger menu.
2. Select + Add storage....
3. Select WebDAV server.
4. Enter 100.100.100.100 for the Hostname.
5. Enter 8080 for the Port.
6. Leave Path empty.
7. Enter any value for Name, such as Tailscale.
8. Select HTTP as the Protocol.
9. Select None for Authentication.
10. Tap Connect and add.

You can now find your WebDAV mount under the locations in the hamburger menu.

[xt-gh-material-files]: https://github.com/zhanghai/MaterialFiles

[xt-material-files]: https://play.google.com/store/apps/details?id=me.zhanghai.android.files&hl=en_US&gl=US&pli=1

[xt-play-store]: https://play.google.com/store/search?q=webdav%20file%20browser&c=apps

## Limitations

* A device [shared][docs-sharing] into your tailnet cannot access any Taildrive folders in your tailnet. Similarly, a device you share to another tailnet cannot access any Taildrive folders in the other tailnet
* Using Taildrive with rclone on client version 1.64.2 or earlier will fail without the --inplace flag. Use [version 1.65.75][pk-1-65-75-unstable] or later to avoid this.

[docs-access-control]: /docs/features/access-control

[docs-edit-tailnet-policy-file]: /docs/features/tailnet-policy-file/manage-tailnet-policies

[docs-grants]: /docs/features/access-control/grants

[docs-sharing]: /docs/features/sharing

[pk-1-65-75-unstable]: https://pkgs.tailscale.com/unstable

[xt-duplicati]: https://www.duplicati.com

[xt-rclone]: https://rclone.org
