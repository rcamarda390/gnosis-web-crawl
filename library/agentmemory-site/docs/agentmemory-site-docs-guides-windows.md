---
title: "Windows setup"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/guides/windows.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Windows setup."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-windows-2.md
---

# Windows setup

> Source: https://www.agent-memory.dev/docs/guides/windows.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Windows setup.

> Run agentmemory on native Windows, set environment variables in PowerShell, and wire MCP and hooks by hand when connect cannot.
agentmemory runs on native Windows 10, Windows 11, and Windows Server 2019 or later. This page covers the parts that differ from macOS and Linux: file locations, PowerShell syntax, and manual MCP and hook setup. For the engine download and WSL2, see [Windows and WSL](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md).

## Where the files live

On Windows, ~ in the other pages means your user profile folder, %USERPROFILE% (for example C:\Users\you).
| What | Location |
| - | - |
| Config file | %USERPROFILE%\.agentmemory\.env |
| Generated secret | %USERPROFILE%\.agentmemory\secret |
| Pinned engine | %USERPROFILE%\.agentmemory\bin\iii.exe |
| Connector backups | %USERPROFILE%\.agentmemory\backups |
| Memory data (state, indexes, generated Compose files) | %APPDATA%\agentmemory by default |
--data-dir or AGENTMEMORY\_DATA\_DIR moves the data directory (both are qualified with a drive on Windows, and the generated Compose project refuses a relative data dir). If APPDATA is unset, or has no drive or UNC prefix, the data directory falls back to %USERPROFILE%\.agentmemory.

## Set configuration

Put settings in %USERPROFILE%\.agentmemory\.env, one NAME=value per line. Do not use export or $env: in this file. agentmemory init creates the file from the bundled template.
```env %USERPROFILE%.agentmemory.env theme={"dark"}
AGENTMEMORY\_LLM\_PROVIDER=anthropic
ANTHROPIC\_API\_KEY=sk-ant-your-key
AGENTMEMORY\_IMPORT\_ROOT="C:\Users\you\My Projects;D:\notes"
```
\* Put a value in double or single quotes when it contains spaces. The parser reads a quoted value up to the closing quote.
\* In an unquoted value, a space followed by # starts a comment.
\* Separate several AGENTMEMORY\_IMPORT\_ROOT folders with ; on Windows.
To set a variable for one PowerShell session, use $env::
```powershell theme={"dark"}
$env:AGENTMEMORY\_URL = "http://localhost:3111"
npx @agentmemory/agentmemory status
```
A value in the environment wins over the same name in .env. It applies only to processes started from that shell. A daemon or agent started another way does not see it, so prefer .env for daemon settings. Restart the daemon after you change .env; see [Configuration](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md).
To call the REST API from PowerShell with the generated secret:
```powershell theme={"dark"}
$secret = (Get-Content "$env:USERPROFILE\.agentmemory\secret" -Raw).Trim()
Invoke-RestMethod -Uri "http://localhost:3111/agentmemory/status" `
-Headers @{ Authorization = "Bearer $secret" }
```
If you set AGENTMEMORY\_SECRET yourself, send that value instead.

## Wire agents with connect first

Install the package globally, so hook paths point at a stable folder:
```powershell theme={"dark"}
npm install -g @agentmemory/agentmemory
agentmemory
agentmemory connect claude-code --with-hooks
```
> [!WARNING]
>
> Do not install hooks from an npx run. npx runs the package from the npm cache under %LOCALAPPDATA%\npm-cache\\_npx. That path contains your user name, which can have a space, and it changes with each version. Hooks that point there stop working. Install globally as shown above, and get the plugin files from the global package folder.
connect writes the same files as on other platforms, under %USERPROFILE%. It backs up each file to %USERPROFILE%\.agentmemory\backups before it changes it. Use the manual steps below only when connect cannot write the file, or when you manage the file yourself.
