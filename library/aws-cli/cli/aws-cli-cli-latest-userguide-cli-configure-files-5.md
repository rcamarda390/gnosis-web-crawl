---
title: "Configuration and credential file settings in the AWS CLI: Where are configuration settings stored?"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuration and credential file settings in the AWS CLI: Where are configuration settings stored?."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files-6.md
---

# Configuration and credential file settings in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuration and credential file settings in the AWS CLI: Where are configuration settings stored?.

## Where are configuration settings stored?

<a name="cli-configure-files-where"></a>

The AWS CLI stores sensitive credential information that you specify with aws configure in a local file named credentials, in a folder named .aws in your home directory. The less sensitive configuration options that you specify with aws configure are stored in a local file named config, also stored in the .aws folder in your home directory.

Storing credentials in the config file
You can keep all of your profile settings in a single file as the AWS CLI can read credentials from the config file. If there are credentials in both files for a profile sharing the same name, the keys in the credentials file take precedence. We suggest keeping credentials in the credentials files. These files are also used by the various language software development kits (SDKs). If you use one of the SDKs in addition to the AWS CLI, confirm if the credentials should be stored in their own file.

Where you find your home directory location varies based on the operating system, but is referred to using the environment variables %UserProfile% in Windows and $HOME or ~ (tilde) in Unix-based systems. You can specify a non-default location for the files by setting the AWS_CONFIG_FILE and AWS_SHARED_CREDENTIALS_FILE environment variables to another local path. See [Configuring environment variables for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md) for details.

When you use a shared profile that specifies an AWS Identity and Access Management (IAM) role, the AWS CLI calls the AWS STS AssumeRole operation to retrieve temporary credentials. These credentials are then stored (in ~/.aws/cli/cache). Subsequent AWS CLI commands use the cached temporary credentials until they expire, and at that point the AWS CLI automatically refreshes the credentials.

## Using named profiles

<a name="cli-configure-files-using-profiles"></a>

If no profile is explicitly defined, the default profile is used.

To use a named profile, add the --profile {{profile-name}} option to your command. The following example lists all of your Amazon EC2 instances using the credentials and settings defined in the user1 profile.

```
$ aws ec2 describe-instances --profile user1
```

To use a named profile for multiple commands, you can avoid specifying the profile in every command by setting the AWS_PROFILE environment variable as the default profile. You can override this setting by using the --profile parameter.

#### [ Linux or macOS ]

```
$ export AWS_PROFILE=user1
```

#### [ Windows ]

```
C:\> setx AWS_PROFILE user1
```

Using [set](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/set_1) to set an environment variable changes the value used until the end of the current command prompt session, or until you set the variable to a different value.

Using [setx](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/setx) to set an environment variable changes the value in all command shells that you create after running the command. It does *not* affect any command shell that is already running at the time you run the command. Close and restart the command shell to see the effects of the change.

Setting the environment variable changes the default profile until the end of your shell session, or until you set the variable to a different value. You can make environment variables persistent across future sessions by putting them in your shell's startup script. For more information, see [Configuring environment variables for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md).
