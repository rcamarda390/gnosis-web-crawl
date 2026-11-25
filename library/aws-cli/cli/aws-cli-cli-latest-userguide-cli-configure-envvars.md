---
title: "Configuring environment variables for the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-envvars.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuring environment variables for the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars-2.md
---

# Configuring environment variables for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-envvars.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring environment variables for the AWS CLI.

Environment variables provide another way to specify configuration options and credentials, and can be useful for scripting.

Precedence of options
+ If you specify an option by using one of the environment variables described in this topic, it overrides any value loaded from a profile in the configuration file.
+ If you specify an option by using a parameter on the AWS CLI command line, it overrides any value from either the corresponding environment variable or a profile in the configuration file.

For more information about precedence and how the AWS CLI determines which credentials to use, see [Configuring settings for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-configure.md).

Topics
+ How to set environment variables
+ AWS CLI supported environment variables

## How to set environment variables

<a name="envvars-set"></a>

The following examples show how you can configure environment variables for the default user.

#### [ Linux or macOS ]

```
$ export AWS_ACCESS_KEY_ID={{AKIAIOSFODNN7EXAMPLE}}
$ export AWS_SECRET_ACCESS_KEY={{wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY}}
$ export AWS_DEFAULT_REGION={{us-west-2}}
```

Setting the environment variable changes the value used until the end of your shell session, or until you set the variable to a different value. You can make the variables persistent across future sessions by setting them in your shell's startup script.

#### [ Windows Command Prompt ]

To set for all sessions

```
C:\> setx AWS_ACCESS_KEY_ID {{AKIAIOSFODNN7EXAMPLE}}
C:\> setx AWS_SECRET_ACCESS_KEY {{wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY}}
C:\> setx AWS_DEFAULT_REGION {{us-west-2}}
```

Using [setx](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/setx) to set an environment variable changes the value used in both the current command prompt session and all command prompt sessions that you create after running the command. It does *not* affect other command shells that are already running at the time you run the command. You may need to restart you terminal for settings to load.

To set for current session only

Using [set](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/set_1) to set an environment variable changes the value used until the end of the current command prompt session, or until you set the variable to a different value.

```
C:\> set AWS_ACCESS_KEY_ID={{AKIAIOSFODNN7EXAMPLE}}
C:\> set AWS_SECRET_ACCESS_KEY={{wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY}}
C:\> set AWS_DEFAULT_REGION={{us-west-2}}
```

#### [ PowerShell ]

```
PS C:\> $Env:AWS_ACCESS_KEY_ID="{{AKIAIOSFODNN7EXAMPLE}}"
PS C:\> $Env:AWS_SECRET_ACCESS_KEY="{{wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY}}"
PS C:\> $Env:AWS_DEFAULT_REGION="{{us-west-2}}"
```

## How to set environment variables (cont. 1)

If you set an environment variable at the PowerShell prompt as shown in the previous examples, it saves the value for only the duration of the current session. To make the environment variable setting persistent across all PowerShell and Command Prompt sessions, store it by using the System application in Control Panel. Alternatively, you can set the variable for all future PowerShell sessions by adding it to your PowerShell profile. See the [PowerShell documentation](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_environment_variables) for more information about storing environment variables or persisting them across sessions.
