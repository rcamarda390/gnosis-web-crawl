---
title: "Access remote desktops using Windows RDP: Step 5: Configure and connect to Windows RDP"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/access-remote-desktops-using-windows-rdp.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Access remote desktops using Windows RDP: Step 5: Configure and connect to Windows RDP."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-access-remote-desktops-using-windows-rdp.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-access-remote-desktops-using-windows-rdp-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-access-remote-desktops-using-windows-rdp-4.md
---

# Access remote desktops using Windows RDP

> Source: https://tailscale.com/docs/solutions/access-remote-desktops-using-windows-rdp.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access remote desktops using Windows RDP: Step 5: Configure and connect to Windows RDP.

## Step 5: Configure and connect to Windows RDP

To connect to a remote Windows PC over your tailnet, first find its Tailscale IP address. To do this, go to the [Machines](https://console.tailscale.com/admin/machines) page of the admin console, locate the device, and copy the 100.x.x.x address. Alternatively, you can use the PC's tailnet hostname or [MagicDNS][docs-magic-dns] name. Now you can configure the app and connect to the remote Windows PC using one of the following methods:

#### macOS

To add a remote Windows PC on macOS, open Windows App and select the + icon. In the PC name field, enter either the Tailscale IP or the MagicDNS name for the remote Windows PC, set the Credentials field to Ask when required, then select Add. In the Windows App, the newly created connection displays.

To connect to the remote Windows PC, right-click on the connection you created and select Connect. Enter the credentials for the remote Windows PC if necessary, then select Continue.

#### Windows

Go to the Remote Desktop Connection app. This comes built-in to Windows so you do not need to download a third-party app. In the Computer field, enter either the Tailscale IP or the MagicDNS name for the remote Windows PC. Enter the credentials for the remote Windows PC if necessary, then select OK.

#### Linux (FreeRDP)

To connect to a remote Windows PC using FreeRDP, run the command substituting the placeholders for the details for the remote Windows PC.

```shell
xfreerdp /u:<username> /p:<password> /v:<hostaddress>
```

#### Linux (Remmina)

To connect to a remote Windows PC using Remmina, create a new connection using the RDP protocol. Enter the remote Windows PC's Tailscale IP or MagicDNS name, along with your Windows username and password. Enable options like clipboard sharing or full screen if needed, then select Connect.

#### Linux (GNOME)

## Step 5: Configure and connect to Windows RDP (cont. 1)

To connect to a remote Windows PC with GNOME Connections, open the app and select the + icon, then Connect to a remote desktop. In the address field, enter the remote Windows PC's Tailscale IP or MagicDNS name, then choose RDP as the connection type. When prompted, enter the remote Windows PC username and password, and select Connect.

#### iOS

To add a remote Windows PC on iOS, open Windows App and select the + icon. In the PC name field, enter either the Tailscale IP or the MagicDNS name for the remote Windows PC, set the Credentials field to Ask when required, then select Add. In the Windows App, the newly created connection displays.

To connect to the remote Windows PC, tap the connection you created and select Connect. Enter the credentials for the remote Windows PC if necessary, then select Continue.

#### Android

To add a remote Windows PC on Android, open the Windows App and select PC connection. In the PC Name field, enter either the Tailscale IP or the MagicDNS name for the remote Windows PC, then select Save.

To connect to the remote Windows PC from Android, tap on the connection you created. Enter the credentials for the remote Windows PC if necessary, then select Continue.

> Tip:
>
> When using any of the apps above, a warning message may display indicating that the computer you are connecting to might not be trusted. If this is a computer you own and trust, you can safely ignore this message. If you're unsure, check with your IT administrator.

> Tip:
>
> If you are trying to connecting to the remote Windows PC from a Windows domain and encounter issues, refer to the [Windows][docs-troubleshooting-windows] section of our troubleshooting content.

Now you can remotely and securely access a remote Windows PC over your tailnet, as if you were physically in front of it.

## Conclusion

In this guide, you configured Windows RDP with Tailscale to create a secure and private connection between devices. Using your tailnet, you can connect to a remote Windows PC without exposing ports or managing network configurations. This setup keeps your remote sessions encrypted and reliable, providing direct access to your desktop environment wherever you are.
