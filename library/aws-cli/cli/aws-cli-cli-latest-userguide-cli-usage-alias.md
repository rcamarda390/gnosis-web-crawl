---
title: "Creating and using aliases in the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-alias.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Creating and using aliases in the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-alias-2.md
---

# Creating and using aliases in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-alias.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Creating and using aliases in the AWS CLI.

Aliases are shortcuts you can create in the AWS Command Line Interface (AWS CLI) to shorten commands or scripts that you frequently use. You create aliases in the alias file located in your configuration folder.

Topics
+ Prerequisites
+ Step 1: Creating the alias file
+ Step 2: Creating an alias
+ Step 3: Calling an alias
+ Alias repository examples
+ Resources

## Prerequisites

<a name="cli-usage-alias-prepreqs"></a>

To use alias commands, you need to complete the following:
+ Install and configure the AWS CLI. For more information, see [Installing or updating to the latest version of the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install.md) and [Authentication and access credentials for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-authentication.md).
+ Use a minimum AWS CLI version of 1.11.24 or 2.0.0.
+ (Optional) To use AWS CLI alias bash scripts, you must use a bash-compatible terminal.

## Step 1: Creating the alias file

<a name="cli-usage-alias-create-file"></a>

To create the alias file, you can use your file navigation and a text editor, or use your preferred terminal by using the step-by-step procedure. To quickly create your alias file, use the following command block.

#### [ Linux and macOS ]

```
$ mkdir -p {{~/.aws/}}cli
$ echo '[toplevel]' > {{~/.aws/}}cli/alias
```

#### [ Windows ]

```
C:\> md %USERPROFILE%\.aws\cli
C:\> echo [toplevel] > {{%USERPROFILE%/.aws/}}cli/alias
```

To create the alias file

1. Create a folder named cli in your AWS CLI configuration folder. By default the configuration folder is ~/.aws/ on Linux or macOS and %USERPROFILE%\.aws\ on Windows. You can create this through your file navigation or by using the following command.

#### [ Linux and macOS ]

   ```
   $ mkdir -p {{~/.aws/}}cli
   ```

#### [ Windows ]

   ```
   C:\> md %USERPROFILE%\.aws\cli
   ```

   The resulting cli folder default path is ~/.aws/cli/ on Linux or macOS and %USERPROFILE%\.aws\cli on Windows.

1. In the cli folder, create a text file named alias with no extension and add [toplevel] to the first line. You can create this file through your preferred text editor or use the following command.

#### [ Linux and macOS ]

   ```
   $ echo '[toplevel]' > {{~/.aws/}}cli/alias
   ```

#### [ Windows ]

   ```
   C:\> echo [toplevel] > {{%USERPROFILE%/.aws/}}cli/alias
   ```

## Step 2: Creating an alias

<a name="cli-usage-alias-create-alias"></a>

You can create an alias using basic commands or bash scripting.

Warning
On Windows, alias arguments are processed by cmd.exe, which expands %VAR% environment variable references even inside double quotes. If delayed expansion is enabled, !VAR! references are also expanded.

## Creating a basic command alias

<a name="cli-usage-alias-create-alias-basic"></a>

You can create your alias by adding a command using the following syntax in the alias file you created in the previous step.

Syntax

```
{{aliasname}} = {{command}} [{{--options}}]
```

The {{aliasname}} is what you call your alias. The {{command}} is the command you want to call, which can include other aliases. You can include options or parameters in your alias, or add them when calling your alias.

The following example creates an alias named aws whoami using the [aws sts get-caller-identity](https://docs.aws.amazon.com/cli/latest/reference/sts/get-caller-identity.html) command. Since this alias calls an existing AWS CLI command, you can write the command without the aws prefix.

```
whoami = sts get-caller-identity
```

The following example takes the previous whoami example and adds the Account filter and text output options.

```
whoami2 = sts get-caller-identity --query {{Account}} --output text
```
