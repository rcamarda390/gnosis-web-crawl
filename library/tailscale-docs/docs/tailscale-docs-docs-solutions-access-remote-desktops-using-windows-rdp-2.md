---
title: "Access remote desktops using Windows RDP: Step 3: Configure Windows RDP"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/access-remote-desktops-using-windows-rdp.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Access remote desktops using Windows RDP: Step 3: Configure Windows RDP."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-access-remote-desktops-using-windows-rdp.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-access-remote-desktops-using-windows-rdp-3.md
---

# Access remote desktops using Windows RDP

> Source: https://tailscale.com/docs/solutions/access-remote-desktops-using-windows-rdp.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access remote desktops using Windows RDP: Step 3: Configure Windows RDP.

## Step 3: Configure Windows RDP

The instructions for configuring Windows RDP vary between Windows distributions. For the purposes of this topic, we'll describe the setup for Windows RDP on Windows 11 Pro. To configure Windows RDP on non-Windows 11 Pro PCs, refer to [Enable Remote Desktop on your PC][xt-ms-rdp-setup].

To enable Windows RDP, go to Settings, System, then select Remote Desktop. Then toggle Remote Desktop to On, and select Confirm.

If there are multiple accounts that you want to access on the remote Windows PC, select Remote Desktop users in the main Remote Desktop page. Select Add, Advanced, Find Now, select the users you want to add, then select OK. Then in the main Remote Desktop users dialog, select OK to confirm.

If you want to make the remote Windows PC reachable after a reboot, you can enable [Unattended mode][docs-run-unattended]. Otherwise, a user will need to log in to the device after each reboot, either in person or through other means.

#### Tailscale UI

Select the Tailscale icon in the Windows system tray, then Preferences, and Run Unattended. Then select Yes to confirm.

#### Tailscale CLI

Open the Command Prompt or PowerShell tool on Windows and run:

```shell
tailscale up --unattended
```

#### System policy

If your organization uses system policies like mobile device management (MDM), you can configure the UnattendedMode policy. For more information, refer to [Set unattended mode][docs-mdm-keys-unattended].

Next, you'll install software on the device you'll use to connect to the remote Windows PC.

## Step 4: Install an RDP app on other devices

To connect to the remote Windows PC from another device in your tailnet, you need to install an application on the device you want to connect from. The following is a list of known supported platforms and suggested apps for each one:

| Platform | Recommended apps                                                                                          |
| -------- | --------------------------------------------------------------------------------------------------------- |
| macOS    | [Windows App][xt-app-macos]                                                                               |
| Windows  | Use the built-in Desktop Connection app                                                                   |
| Linux    | [FreeRDP][xt-app-linux-freerdp], [Remmina][xt-app-linux-remmina], [GNOME Connections][xt-app-linux-gnome] |
| iOS      | [Windows App Mobile][xt-app-ios]                                                                          |
| Android  | [Windows App][xt-app-android]                                                                             |

For more information about the supported platforms, installation and configuration instructions, refer to [Get started with Windows App to connect to devices and apps][xt-ms-rdp-apps].

Next, you'll connect to the remote Windows PC.
