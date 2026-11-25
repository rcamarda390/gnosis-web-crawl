---
title: "Troubleshooting errors for the AWS CLI: Command not found errors (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Troubleshooting errors for the AWS CLI: Command not found errors (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting-6.md
---

# Troubleshooting errors for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-troubleshooting.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting errors for the AWS CLI: Command not found errors (cont. 1).

## Command not found errors (cont. 1)

Possible cause: The AWS CLI does not have permissions (Linux)
If the aws command cannot be found after first installing or updating the AWS CLI on Linux, it might not have execute permissions for the folder it installed in. Run the following command with the PATH to your AWS CLI installation,to provide [chmod](https://en.wikipedia.org/wiki/Chmod) permissions to the AWS CLI:

```
$ sudo chmod -R 755 {{/usr/local/aws-cli/}}
```
Back to top

Possible cause: The operating system PATH was not updated during installation
*Example error text:*

```
$ aws --version
command not found: aws
```
You might need to add the aws executable to your operating system's PATH environment variable. To add the AWS CLI to your PATH, use the following instructions for your operating system.

1. Find your shell's profile script in your user directory. If you're not sure which shell you have, run echo $SHELL.

   ```
   $ ls -a ~
   .  ..  .bash_logout  .bash_profile  .bashrc  Desktop  Documents  Downloads
   ```
   + Bash – .bash_profile, .profile, or .bash_login
   + Zsh – .zshrc
   + Tcsh – .tcshrc, .cshrc, or .login

1. Add an export command to your profile script. The following command adds your local bin to the current PATH variable.

   ```
   export PATH={{/usr/local/bin}}:$PATH
   ```

1. Reload the updated profile into your current session.

   ```
   $ source ~/{{.bash_profile}}
   ```

1. In a Windows Command Prompt, use the where command with the /R {{path}} parameter to find the aws file location. The results return all folders containing aws.

   ```
   C:\> where /R c:\ aws
   c:\Program Files\Amazon\AWSCLIV2\aws.exe
   ...
   ```

   By default, the AWS CLI version 2 is located in:

   ```
   c:\Program Files\Amazon\AWSCLIV2\aws.exe
   ```

1. Press the Windows key and enter environment variables.

1. From the list of suggestions, choose Edit environment variables for your account.

1. Choose PATH, and then choose Edit.

## Command not found errors (cont. 2)

1. Add the path you found in the first step into the Variable value field, for example, {{C:\\Program Files\\Amazon\\AWSCLIV2\\aws.exe}}.

1. Choose OK twice to apply the new settings.

1. Close any running command prompts and reopen the command prompt window.

Back to top
