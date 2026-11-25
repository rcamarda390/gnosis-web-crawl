---
title: "Install Edge directly"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/install-direct.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Install Edge directly."
relates_to:
  - by-subject/bifrost/edge/bifrost-edge-install-direct-2.md
---

# Install Edge directly

> Source: https://docs.getbifrost.ai/edge/install-direct.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Install Edge directly.

> Download and install Bifrost Edge on an individual macOS, Windows, or Linux device.

Use direct installation for a pilot, a test device, or a device that is not managed through MDM. The user or installer needs local administrator privileges to install the system service and establish certificate trust.

Complete [Prepare identity and access](by-subject/bifrost/edge/bifrost-edge-setup-bifrost.md) and [Configure Edge](by-subject/bifrost/edge/bifrost-edge-setup-edge-control.md) first. The device user must be able to sign in to Bifrost with SSO.

## 1. Download the package

Use the organization-specific Edge download location provided during onboarding. Select the package that matches the device:

| Operating system | Architecture | Package |
| - | - | - |
| macOS | Apple Silicon (arm64) | macos-arm64.pkg |
| Windows | x64 | windows-amd64.msi |
| Windows | ARM64 | windows-arm64.msi |
| Debian or Ubuntu | x64 | linux-amd64.deb |
| Debian or Ubuntu | ARM64 | linux-arm64.deb |
| RHEL or Fedora | x64 | linux-amd64.rpm |
| RHEL or Fedora | ARM64 | linux-arm64.rpm |

macOS Intel devices are not a supported Edge target.

## 2. Choose how the device receives the Bifrost URL

The agent needs the HTTPS URL of your Bifrost deployment. For a direct installation, use either method below.

> [tab] Enter it from the tray
>
> Install the package without a managed config.json. The tray initially reports that configuration is required. Select Sign in, enter the Bifrost deployment URL when prompted, and let the agent apply the configuration. Select Sign in again after the configuration has been applied.

> [tab] Create config.json first
>
> Create this file before or after installing the package:
>
> ```json theme={null}
> {
>   "base_url": "https://<your-bifrost-host>"
> }
> ```
>
> Put it at the platform's managed path:
>
> | Operating system | Path |
> | - | - |
> | macOS | /Library/Application Support/Bifrost Edge/config.json |
> | Windows | %ProgramData%\BifrostEdge\config.json |
> | Linux | /etc/bifrost-edge/config.json |
>
> The agent watches for this file and applies a new or changed base URL without requiring the package to be reinstalled.

> [!WARNING]
>
> Use the externally reachable HTTPS origin for Bifrost, without an API path. Edge upgrades non-loopback http:// service URLs to HTTPS.

## 3. Install the package

> [tab] macOS
>
> Open macos-arm64.pkg and complete the Installer prompts, or install it from Terminal:
>
> ```bash theme={null}
> sudo installer -pkg macos-arm64.pkg -target /
> ```
>
> The package installs a privileged background service and a menu-bar agent for the signed-in user.

> [tab] Windows
>
> Run the MSI from an elevated PowerShell. Use the ARM64 filename on an ARM device.
>
> ```powershell theme={null}
> msiexec /i windows-amd64.msi /qn
> ```
>
> The installer registers and starts the BifrostEdge Windows service and installs the tray application.

> [tab] Debian / Ubuntu
>
> Use the ARM64 filename on an ARM device.
>
> ```bash theme={null}
> sudo apt install ./linux-amd64.deb
> ```

> [tab] RHEL / Fedora
>
> Use the ARM64 filename on an ARM device.
>
> ```bash theme={null}
> sudo dnf install ./linux-amd64.rpm
> ```
