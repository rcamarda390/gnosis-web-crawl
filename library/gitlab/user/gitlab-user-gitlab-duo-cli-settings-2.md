---
title: "GitLab Duo CLI settings: File format"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/settings
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo CLI settings: File format."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-settings.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-settings-3.md
---

# GitLab Duo CLI settings

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/settings · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo CLI settings: File format.

## File format

The file must contain a JSON object, and can include comments (// and /* */) and trailing commas.
When you change a setting in the /settings panel, the GitLab Duo CLI keeps your comments, formatting,
and any keys it does not recognize.

The following example sets every setting to its default value:

```json
{
  "telemetry": {
    "enabled": true
  },
  "showWorkItemsInNewSessions": true,
  "goalFlowInWelcomePrompts": true,
  "notifications": {
    "channel": "auto" // or "disabled"
  },
  "theme": "auto", // or "dark", "light", "dark-high-contrast", "light-high-contrast"
  "defaultMode": "build" // or "plan", "auto"
}
```

## Invalid files and values

The GitLab Duo CLI never deletes or rewrites the file to fix it:

- If the file is not valid JSON, the GitLab Duo CLI ignores the whole file and logs a warning.
- If a setting has an invalid value, the GitLab Duo CLI ignores that setting and logs a warning.
- If the GitLab Duo CLI does not recognize a setting, for example one from a newer version, it ignores that setting.

If the file is read-only, changes you make in the /settings panel apply to the current session only.

## Default mode

The defaultMode setting sets the mode that every new session starts in.
It applies to every new or resumed session, including sessions you start with /new.
To switch modes in the current session only, press <kbd>Tab</kbd>.

Consider the following when you set a default mode:

- The GitLab Duo CLI reads defaultMode only from your settings file.
  Project settings and the managed settings file cannot set it.
- If the default mode is auto but the session does not offer auto mode, the session starts in
  build mode and the GitLab Duo CLI displays a notice. Auto mode is not available when you use
  --dangerously-skip-permissions. For more information, see [auto mode](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use.md).
- If the value is not build, plan, or auto, the GitLab Duo CLI ignores it and uses build.
- The /goal command keeps the mode you selected before you ran it.

## Managed settings file

- [Introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.27.0) in GitLab Duo CLI 9.27.0, during the GitLab 19.5 release.

To enforce settings, system administrators deploy a managed settings file to each machine.
For example, they can use a mobile device management tool or group policy.

Settings in the managed settings file take precedence over command-line options, environment variables,
and the settings file, including changes users make in the settings panel.

Enforced settings cannot be changed by users. Settings not in the file remain under user control.

## File location

The GitLab Duo CLI reads the file from a fixed location that can't be changed:

| Operating system                  | Path                                                            |
|-----------------------------------|-----------------------------------------------------------------|
| Linux and other operating systems | /etc/gitlab/duo/settings.managed.json                         |
| macOS                             | /Library/Application Support/GitLab/duo/settings.managed.json |
| Windows                           | C:\Program Files\GitLab\duo\settings.managed.json             |

Restrict write access to system administrators and grant read-only access
to all other users.

The GitLab Duo CLI reads the file when it starts.
Changes to the file apply the next time users start the GitLab Duo CLI.

In Windows Subsystem for Linux (WSL), the GitLab Duo CLI reads the Linux path inside the
distribution, and Windows group policy does not apply.
