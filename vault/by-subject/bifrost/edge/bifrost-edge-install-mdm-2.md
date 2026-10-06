---
title: "Deploy Edge with MDM: Windows with Intune or another MDM"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/install-mdm.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Deploy Edge with MDM: Windows with Intune or another MDM."
relates_to: ["bifrost-edge-install-mdm"]
---

# Deploy Edge with MDM

> Source: https://docs.getbifrost.ai/edge/install-mdm.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Deploy Edge with MDM: Windows with Intune or another MDM.

## Windows with Intune or another MDM

Use `windows-amd64.intunewin` for x64 Intune deployments. For another MDM, or for Windows ARM64, use the matching MSI package.

<Steps>
  <Step title="Install the package in the system context">
    Use the matching architecture and run the MSI silently:

    ```powershell theme={null}
    msiexec /i "windows-amd64.msi" /qn
    ```
  </Step>

  <Step title="Push config.json">
    Use a device script or remediation to write `%ProgramData%\BifrostEdge\config.json`:

    ```powershell theme={null}
    $dir = Join-Path $env:ProgramData "BifrostEdge"
    $path = Join-Path $dir "config.json"
    New-Item -ItemType Directory -Force -Path $dir | Out-Null
    $config = @'
    {
      "base_url": "https://<your-bifrost-host>"
    }
    '@
    [System.IO.File]::WriteAllText(
      $path,
      $config,
      (New-Object System.Text.UTF8Encoding($false))
    )
    ```
  </Step>
</Steps>

No separate CA profile is required on Windows. The elevated agent installs the active CA into the Windows Root certificate store.

## Linux with fleet-management tooling

Deploy the `.deb` package to Debian/Ubuntu devices or the `.rpm` package to RHEL/Fedora devices, using the package that matches the device architecture. In the same policy or play, write `config.json` to `/etc/bifrost-edge/config.json` with mode `0644`.

No separate CA profile is required on Linux. The agent installs the CA into the system trust store. For browser interception, ensure `certutil` is available through `libnss3-tools` on Debian/Ubuntu or `nss-tools` on RHEL/Fedora.

## Restart computers after CA trust

After the active CA is delivered and trusted, restart each computer before testing Edge traffic. A full computer restart is required for the CA certificate change to take effect. Repeat the restart whenever the active CA is replaced.

On macOS, restart after the trusted-root profile and Edge package are installed. On Windows and Linux, restart after the agent has received and installed the active CA.

## Rollout order

The package and managed `config.json` can arrive in either order; the agent watches for the file. On macOS, deploy the trusted-root profile before testing interception so users are not left with an authorization request they cannot approve.

Start with a small pilot group. Continue to [Sign in and verify](/edge/sign-in-and-verify) before expanding the assignment.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
