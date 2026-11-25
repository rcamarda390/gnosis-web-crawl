---
title: "Contribution Points: Configuration property schema (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/contribution-points.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Contribution Points: Configuration property schema (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-7.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-9.md
---

# Contribution Points

> Source: https://code.visualstudio.com/api/references/contribution-points.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Contribution Points: Configuration property schema (cont. 4).

## Configuration property schema (cont. 4)

- application - Settings that apply to all instances of VS Code and can only be configured in user settings.
- machine - Machine specific settings that can be set only in user settings or only in remote settings. For example, an installation path which shouldn't be shared across machines. The value of these settings will not be synchronized.
- machine-overridable - Machine specific settings that can be overridden by workspace or folder settings. The value of these settings will not be synchronized.
- window - Windows (instance) specific settings which can be configured in user, workspace, or remote settings.
- resource - Resource settings, which apply to files and folders, and can be configured in all settings levels, even folder settings.
- language-overridable - Resource settings that can be overridable at a language level.

The following table summarizes how each scope behaves with respect to overrides, multi-root workspaces, remote environments, and language-specific configuration:

| Scope | Overridable in workspace | Overridable in workspace folder (multiroot) | Remote inherits local user settings | Overridable remotely | Overridable at language level |
| --- | --- | --- | --- | --- | --- |
| application | No | No | Yes | No | No |
| machine | No | No | No | Yes (implicitly, as not inherited) | No |
| machine-overridable | Yes | Yes | No | Yes (implicitly, as not inherited) | No |
| window | Yes | No | Yes | Yes | No |
| resource | Yes | Yes | Yes | Yes | No |
| language-overridable | Yes | Yes | Yes | Yes | Yes |

Column details:

## Configuration property schema (cont. 5)

- Overridable in workspace: Whether the setting can be configured or overridden in workspace settings (or in folder settings for single-root workspaces).
- Overridable in workspace folder (multiroot): Whether the setting can be customized per folder in a multi-root workspace scenario.
- Remote inherits local user settings: Whether a remote window inherits the local user settings value when no remote value is set.
- Overridable remotely: Whether the setting can be configured in remote settings.
- Overridable at language level: Whether the setting supports language-specific overrides (for example, "[typescript]": { ... }).
- Settings Sync: Settings marked with machine or machine-overridable scope are machine specific and excluded from Settings Sync by default.

Below are example configuration scopes from the built-in Git extension:

```json
{
  "contributes": {
    "configuration": {
      "title": "Git",
      "properties": {
        "git.alwaysSignOff": {
          "type": "boolean",
          "scope": "resource",
          "default": false,
          "description": "%config.alwaysSignOff%"
        },
        "git.ignoredRepositories": {
          "type": "array",
          "default": [],
          "scope": "window",
          "description": "%config.ignoredRepositories%"
        },
        "git.autofetch": {
          "type": [
            "boolean",
            "string"
          ],
          "enum": [
            true,
            false,
            "all"
          ],
          "scope": "resource",
          "markdownDescription": "%config.autofetch%",
          "default": false,
          "tags": [
            "usesOnlineServices"
          ]
        }
      }
    }
  }
}
```

You can see that git.alwaysSignOff has resource scope and can be set per user, workspace, or folder, while the ignored repositories list with window scope applies more globally for the VS Code window or workspace (which might be multi-root).

#### ignoreSync
