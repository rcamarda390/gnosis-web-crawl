---
title: "Configuring command completion in the AWS CLI: Enable command completion"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-completion.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuring command completion in the AWS CLI: Enable command completion."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-completion.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-completion-2.md
---

# Configuring command completion in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-completion.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring command completion in the AWS CLI: Enable command completion.

## Enable command completion

<a name="cli-command-completion-enable"></a>

After confirming the completer is in your path, enable command completion by running the appropriate command for the shell that you're using. You can add the command to your shell's profile to run it each time you open a new shell. In each command, replace the {{/usr/local/bin/}} path with the one found on your system in Confirm the completer's folder is in your path.
+ bash – Use the built-in command complete.

  ```
  $ complete -C '{{/usr/local/bin/}}aws_completer' aws
  ```

  Add the previous command to ~/.bashrc to run it each time you open a new shell. Your ~/.bash_profile should source ~/.bashrc to ensure that the command is also run in login shells.
+  zsh – To run command completion, you need to run bashcompinit by adding the following autoload line at the end of your ~/.zshrc profile script.

  ```
  $ autoload bashcompinit && bashcompinit
  $ autoload -Uz compinit && compinit
  ```

  To enable command completion, use the built-in command complete.

  ```
  $ complete -C '{{/usr/local/bin/}}aws_completer' aws
  ```

  Add the previous commands to ~/.zshrc to run it each time you open a new shell.
+  tcsh – Complete for tcsh takes a word type and pattern to define the completion behavior.

  ```
  > complete aws 'p/*/`aws_completer`/'
  ```

  Add the previous command to ~/.tcshrc to run it each time you open a new shell.

After you've enabled command completion, Verify command completion is working.

## Verify command completion

<a name="cli-command-completion-test"></a>

After enabling command completion, reload your shell, enter a partial command, and press Tab to see the available commands.

```
$ aws s{{TAB}}
s3              ses             sqs             sts             swf
s3api           sns             storagegateway  support
```

## Configuring command completion on Windows

<a name="cli-command-completion-windows"></a>

Note
For information on how PowerShell handles their completion, including their various completion keys, see [about\_Tab\_Expansion](https://docs.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_tab_expansion) in the *Microsoft PowerShell Docs*.

To enable command completion for PowerShell on Windows, complete the following steps in PowerShell.

1. Open your $PROFILE with the following command.

   ```
   PS C:\> Notepad $PROFILE
   ```

   If you do not have a $PROFILE, create a user profile using the following command.

   ```
   PS C:\> if (!(Test-Path -Path $PROFILE ))
   { New-Item -Type File -Path $PROFILE -Force }
   ```

   For more information on PowerShell profiles, see [How to Use Profiles in Windows PowerShell ISE](https://docs.microsoft.com/en-us/powershell/scripting/windows-powershell/ise/how-to-use-profiles-in-windows-powershell-ise) on the *Microsoft Docs* website.

1. To enable command completion, add the following code block to your profile, save, and then close the file.

   ```
   Register-ArgumentCompleter -Native -CommandName aws -ScriptBlock {
       param($commandName, $wordToComplete, $cursorPosition)
           $env:COMP_LINE=$wordToComplete
           if ($env:COMP_LINE.Length -lt $cursorPosition){
               $env:COMP_LINE=$env:COMP_LINE + " "
           }
           $env:COMP_POINT=$cursorPosition
           aws_completer.exe | ForEach-Object {
               [System.Management.Automation.CompletionResult]::new($_, $_, 'ParameterValue', $_)
           }
           Remove-Item Env:\COMP_LINE
           Remove-Item Env:\COMP_POINT
   }
   ```

1. After enabling command completion, reload your shell, enter a partial command, and press Tab to cycle through the available commands.

   ```
   $ aws s{{Tab}}
   ```

   ```
   $ aws {{s3}}
   ```

   To see all available commands available to your completion, enter a partial command and press Ctrl \+ Space.

## Configuring command completion on Windows (cont. 1)

   ```
   $ aws s{{Ctrl + Space}}
   s3              ses             sqs             sts             swf
   s3api           sns             storagegateway  support
   ```
