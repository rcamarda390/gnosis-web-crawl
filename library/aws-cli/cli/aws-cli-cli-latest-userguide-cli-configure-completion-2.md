---
title: "Configuring command completion in the AWS CLI: Confirm the completer's folder is in your path"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-completion.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuring command completion in the AWS CLI: Confirm the completer's folder is in your path."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-completion.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-completion-3.md
---

# Configuring command completion in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-completion.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring command completion in the AWS CLI: Confirm the completer's folder is in your path.

## Confirm the completer's folder is in your path

<a name="cli-command-completion-path"></a>

For the AWS completer to work successfully, the aws_completer needs to be in your shell's path. The which command can check if the completer is in your path.

```
$ which aws_completer
/usr/local/bin/aws_completer
```

If the which command can't find the completer, then use the following steps to add the completer's folder to your path.

#### Step 1: Locate the AWS completer
<a name="cli-command-completion-locate"></a>

 The location of the AWS completer can vary depending on the installation method used.
+ Package Manager - Programs such as pip, yum, brew, and apt-get typically install the AWS completer (or a symlink to it) to a standard path location.
  + If you used pip without the --user parameter, the default path is /usr/local/bin/aws_completer.
  + If you used pip with the --user parameter the default path is /home/{{username}}/.local/bin/aws_completer.
+ Bundled Installer - If you used the bundled installer, the default path is /usr/local/bin/aws_completer.

If all else fails, you can use the find command to search your file system for the AWS completer.

```
$ find / -name aws_completer
/usr/local/bin/aws_completer
```

#### Step 2: Identify your shell
<a name="cli-command-completion-shell"></a>

To identify which shell you're using, you can use one of the following commands.
+ echo $SHELL – Displays the shell's program file name. This usually matches the name of the in-use shell, unless you launched a different shell after logging in.

  ```
  $ echo $SHELL
  /bin/bash
  ```
+ ps – Displays the processes running for the current user. One of them is the shell.

  ```
  $ ps
    PID TTY          TIME CMD
   2148 pts/1    00:00:00 bash
   8756 pts/1    00:00:00 ps
  ```

#### Step 3: Add the completer to your path
<a name="cli-command-completion-path-add"></a>

1. Find your shell's profile script in your user folder.

## Confirm the completer's folder is in your path (cont. 1)

   ```
   $ ls -a ~/
   .  ..  .bash_logout  .bash_profile  .bashrc  Desktop  Documents  Downloads
   ```
   + Bash– .bash_profile, .profile, or .bash_login
   + Zsh– .zshrc
   + Tcsh– .tcshrc, .cshrc, or .login

1. Add an export command at the end of your profile script that's similar to the following example. Replace {{/usr/local/bin/}} with the folder that you discovered in the previous section.

   ```
   export PATH={{/usr/local/bin/}}:$PATH
   ```

1. Reload the profile into the current session to put those changes into effect. Replace {{.bash_profile}} with the name of the shell script you discovered in the first section.

   ```
   $ source ~/{{.bash_profile}}
   ```
