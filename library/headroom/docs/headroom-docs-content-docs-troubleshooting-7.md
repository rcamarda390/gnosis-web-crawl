---
title: "Troubleshooting: Windows: Defender blocks ast-grep-cli (sg.exe) during install"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/troubleshooting.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Troubleshooting: Windows: Defender blocks ast-grep-cli (sg.exe) during install."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-troubleshooting.md
  - by-subject/headroom/docs/headroom-docs-content-docs-troubleshooting-6.md
  - by-subject/headroom/docs/headroom-docs-content-docs-troubleshooting-8.md
---

# Troubleshooting

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/troubleshooting.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Troubleshooting: Windows: Defender blocks ast-grep-cli (sg.exe) during install.

## Windows: Defender blocks ast-grep-cli (sg.exe) during install

Symptom: On Windows, uv tool install "headroom-ai[all]" (or pip install) fails while installing the ast-grep-cli wheel, and Windows Defender flags sg.exe:

```text
error: Failed to install: ast_grep_cli-0.44.1-py3-none-win_amd64.whl (ast-grep-cli==0.44.1)
Caused by: failed to open file ...\ast_grep_cli-0.44.1.data\scripts\sg.exe:
The operation did not complete successfully because the file contains a virus
or potentially unwanted software. (os error 225)

Threat: Trojan:Win64/Lazy!MTB
```

Cause: A known false positive in the upstream ast-grep-cli wheel's bundled sg.exe ([ast-grep/ast-grep#2799](https://github.com/ast-grep/ast-grep/issues/2799)), not a Headroom issue. ast-grep is a base dependency, so the block also affects the [proxy] extra. Headroom uses ast-grep only for optional AST-based Read-output outlining and runs normally without it — the only impact is the install-time quarantine.

Workarounds (safest first):

1. Run the proxy in Docker — no local wheel is installed, so Defender is never triggered. See [Docker install](https://github.com/docs/docker-install); the image is ghcr.io/headroomlabs-ai/headroom.

2. Restore the file from quarantine and retry — open Windows Security → Virus & threat protection → Protection history, select the sg.exe detection, choose Restore, then re-run the install command. This changes no persistent settings.

3. Add a temporary, scoped Defender exclusion during install (last resort; requires an elevated PowerShell). Only do this if you accept excluding a *known false positive*, and remove the exclusion afterward:

   ```powershell
   # Scope the exclusion to uv's tools directory, install, then remove it
   $uvTools = (uv tool dir)
   Add-MpPreference -ExclusionPath $uvTools
   uv tool install "headroom-ai[all]"
   Remove-MpPreference -ExclusionPath $uvTools
   ```

   Do not disable Defender wholesale — keep the exclusion narrow and temporary.

## Windows: Defender blocks ast-grep-cli (sg.exe) during install (cont. 1)

4. Report the false positive to Microsoft so a corrected signature ships for everyone: submit sg.exe at the [Microsoft Security Intelligence sample submission](https://www.microsoft.com/en-us/wdsi/filesubmission) page.

## uv build errors: "src does not appear to be a Python project"

Symptom: uv tool install "headroom-ai[all]" fails to build a dependency (commonly litellm or cryptography) with:

```text
error: Failed to build: <package>==<version>
Caused by: `src does not appear to be a Python project, as neither `pyproject.toml`
nor `setup.py` are present`
```

or a wheel install fails with Unknown wheel data type: .DS_Store.

Cause: Corrupted or stale entries in uv's local build/wheel cache, not a Headroom dependency-pin problem. Headroom does not pin exact versions of litellm or cryptography that would trigger this.

Fix: clear uv's cache and reinstall:

```bash
uv cache clean
uv tool install "headroom-ai[all]"
```

To clear the cache for just one package instead:

```bash
uv cache clean litellm
```

If the failure is specifically for ast-grep-cli==0.44.1, that release is already excluded by Headroom's dependency pin (ast-grep-cli>=0.30.0,!=0.44.1) due to a compromised supply-chain build ([ast-grep/ast-grep#2799](https://github.com/ast-grep/ast-grep/issues/2799)) — uv cache clean and a plain reinstall should pick up a safe version automatically.
