---
title: "Keep Tailscale running when I'm not logged in to my computer: Troubleshooting"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/how-to/run-unattended.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Keep Tailscale running when I'm not logged in to my computer: Troubleshooting."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-run-unattended.md
---

# Keep Tailscale running when I'm not logged in to my computer

> Source: https://tailscale.com/docs/how-to/run-unattended.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Keep Tailscale running when I'm not logged in to my computer: Troubleshooting.

## Troubleshooting

If other users cannot switch profiles or change the Tailscale configuration, unattended mode might be enabled by another user. Unattended mode gives the user who enabled it exclusive control of the Tailscale configuration on the device. Other users cannot switch profiles or make configuration changes until unattended mode is disabled.

If unattended mode cannot be disabled because the Windows user who enabled it has been deactivated or can no longer access the device, disable it using the UnattendedMode policy or by running the Tailscale CLI as Local System with [Sysinternals PsExec][xt-ms-psexec]:

```powershell
psexec -s -i "C:\Program Files\Tailscale\tailscale.exe" set --unattended=false
```

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-key-expiry]: /docs/features/access-control/key-expiry

[docs-mdm-keys-unattended]: /docs/features/tailscale-system-policies#set-unattended-mode

[docs-secure-rdp-windows]: /docs/solutions/access-remote-desktops-using-windows-rdp

[docs-tailscaled]: /docs/reference/tailscaled

[xt-gh-tailscale-issue-987]: https://github.com/tailscale/tailscale/issues/987

[xt-ms-psexec]: https://learn.microsoft.com/en-us/sysinternals/downloads/psexec
