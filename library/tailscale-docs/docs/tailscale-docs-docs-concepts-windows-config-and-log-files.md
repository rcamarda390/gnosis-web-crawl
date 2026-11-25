---
title: "Windows configuration and log files"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/windows-config-and-log-files.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Windows configuration and log files."
relates_to:
---

# Windows configuration and log files

> Source: https://tailscale.com/docs/concepts/windows-config-and-log-files.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Windows configuration and log files.

Last validated Nov 4, 2026

In most cases, there is no need to access the Tailscale configuration or log files.

> Warning:
>
> The exact structure and contents of these directories and registry keys are subject to change and should not be relied upon. Under normal circumstances, there is no need to access or modify them manually because doing so might interfere with how the client functions.

## User Account AppData

Various files may be located in the AppData directory.

```
%LocalAppData%\Tailscale
```

AppData steps

1. Open the Windows Run dialog box with WINDOWS+R.

2. Type the path to the Tailscale directory.

   ```
   %LocalAppData%\Tailscale
   ```

3. Select OK.

## System Service ProgramData

Various files may be located in the ProgramData directory.

```
%ProgramData%\Tailscale
```

ProgramData steps

1. Open the Windows Start Menu and search for "PowerShell".

2. Right-click on PowerShell and select Run as administrator.

3. Accept prompts to confirm running as administrator.

4. Type the path to the Tailscale directory.

   ```powershell
   cd $Env:ProgramData\Tailscale
   ```

5. Inspect the contents of the directory.

   ```powershell
   dir
   ```

### Prevent sensitive information leaks

> Warning:
>
> Unless [state storage encryption][docs-secure-node-state-storage] is enabled on the device, %ProgramData%\Tailscale\server-state.conf might contain plaintext private node keys and other sensitive information. This file should generally not be shared externally.

## Local system registry

Registry policies to be used with Tailscale are listed in our [MDM deployment with Windows guide][docs-windows-mdm].

Locations to check for registry keys can include the following:

```
HKEY_LOCAL_MACHINE\Software\Policies\Tailscale
HKEY_LOCAL_MACHINE\Software\Tailscale IPN
HKEY_CURRENT_USER\Software\Policies\Tailscale
HKEY_CURRENT_USER\Software\Tailscale IPN
```

## Clean reinstall or complete uninstall

If you do need to completely remove Tailscale's local state, to either achieve a clean reinstall or permanently remove the client, you can delete the directories and registry keys after [uninstalling][docs-uninstall] Tailscale.

## Diagnose issues

If Tailscale Support requests log files to diagnose specific issues, you may need to check the following locations:

```
%ProgramData%\Tailscale\Logs
```

[docs-secure-node-state-storage]: /docs/features/secure-node-state-storage

[docs-uninstall]: /docs/features/client/uninstall

[docs-windows-mdm]: /docs/integrations/mdm/windows-mdm
