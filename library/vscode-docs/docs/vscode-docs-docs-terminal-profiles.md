---
title: "Terminal Profiles"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/terminal/profiles.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Terminal Profiles."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-profiles-2.md
---

# Terminal Profiles

> Source: https://code.visualstudio.com/docs/terminal/profiles.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Terminal Profiles.

Terminal profiles are platform-specific shell configurations comprised of an executable path, arguments, and other customizations. By default several profiles are automatically detected which can be customized or added to.

Example profile:

```jsonc
{
  "terminal.integrated.profiles.windows": {
    "Custom Init": {
      "path": "pwsh.exe",
      "args": [
         "-noexit",
         "-file",
         "${env:APPDATA}\\PowerShell\\custom-init.ps1"
      ]
    }
  },
  "terminal.integrated.defaultProfile.windows": "Custom Init"
}
```

You can use variables in terminal profiles as shown in the example above with the APPDATA environment variable. There is a list of available variables in the [Variables Reference](by-subject/vscode-docs/docs/vscode-docs-docs-reference-variables-reference.md) topic.

Configure your default profile by running the Terminal: Select Default Profile command, which is also accessible via the new terminal dropdown.

Select Default Profile is located at the bottom of the dropdown menu attached to the new terminal button

The default terminal profile shell defaults to $SHELL on Linux and macOS and PowerShell on Windows. VS Code will automatically detect most standard shells that can then be configured as the default.

## Configuring profiles

To create a new profile, run the Terminal: Select Default Profile command and activate the configure button on the right side of the shell to base it on. This will add a new entry to your settings that can be tweaked manually in your settings.json file.

Profiles can be created using either a path or a source, as well as a set of optional arguments. A source is available only on Windows and can be used to let VS Code detect the install of either PowerShell or Git Bash. Alternatively, a path pointing directly to the shell executable can be used. Here are some example profile configurations:

```json
{
  "terminal.integrated.profiles.windows": {
    "PowerShell -NoProfile": {
      "source": "PowerShell",
      "args": ["-NoProfile"]
    }
  },
  "terminal.integrated.profiles.linux": {
    "zsh (login)": {
      "path": "zsh",
      "args": ["-l"]
    }
  }
}
```

Other arguments supported in profiles include:

* overrideName: A boolean indicating whether or not to replace the dynamic terminal title that detects what program is running with the static profile name.
* env: A map defining environment variables and their values, set the variable to null to delete it from the environment. This can be configured for all profiles using the terminal.integrated.env.<platform> setting.
* icon: An icon ID to use for the profile.
* color: A theme color ID to style the icon.

> [!TIP]
> Path, args, and env all support [resolving variables](by-subject/vscode-docs/docs/vscode-docs-docs-reference-variables-reference.md)

The default profile can be defined manually with the terminal.integrated.defaultProfile.* settings. This should be set to the name of an existing profile:

```json
{
  "terminal.integrated.profiles.windows": {
    "my-pwsh": {
      "source": "PowerShell",
      "args": ["-NoProfile"]
    }
  },
  "terminal.integrated.defaultProfile.windows": "my-pwsh"
}
```

## Configuring profiles (cont. 1)

> [!TIP]
> The integrated terminal shell is running with the permissions of VS Code. If you need to run a shell command with elevated (administrator) or different permissions, use platform utilities such as runas.exe within a terminal.

## Removing built-in profiles

To remove a built-in profile and prevent it from showing up in the new terminal dropdown, set the name of the profile to null. For example, to remove the Git Bash profile on Windows, use this setting:

```json
{
  "terminal.integrated.profiles.windows": {
    "Git Bash": null
  }
}
```
