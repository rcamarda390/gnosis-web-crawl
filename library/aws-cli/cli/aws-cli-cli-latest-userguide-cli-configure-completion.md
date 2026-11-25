---
title: "Configuring command completion in the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-completion.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuring command completion in the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-completion-2.md
---

# Configuring command completion in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-completion.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring command completion in the AWS CLI.

The AWS Command Line Interface (AWS CLI) includes a bash-compatible command-completion feature that enables you to use the Tab key to complete a partially entered command. On most systems you need to configure this manually.

For information on the AWS CLI version 2 auto-prompt feature instead, see [Enabling and using command prompts in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-prompting.md).

Topics
+ How it works
+ Configuring command completion on Linux or macOS
+ Configuring command completion on Windows

## How it works

<a name="cli-command-completion-about"></a>

When you partially enter a command, parameter, or option, the command-completion feature either automatically completes your command or displays a suggested list of commands. To prompt command completion, you partially enter in a command and press the completion key, which is typically {{Tab}} in most shells.

The following examples show different ways that you can use command completion:
+ Partially enter a command and press {{Tab}} to display a suggested list of commands.

  ```
  $ aws dynamodb d{{TAB}}
  delete-backup                        describe-global-table
  delete-item                          describe-global-table-settings
  delete-table                         describe-limits
  describe-backup                      describe-table
  describe-continuous-backups          describe-table-replica-auto-scaling
  describe-contributor-insights        describe-time-to-live
  describe-endpoints
  ```
+ Partially enter a parameter and press {{Tab}} to display a suggested list of parameters.

  ```
  $ aws dynamodb delete-table --{{TAB}}
  --ca-bundle              --endpoint-url           --profile
  --cli-connect-timeout    --generate-cli-skeleton  --query
  --cli-input-json         --no-paginate            --region
  --cli-read-timeout       --no-sign-request        --table-name
  --color                  --no-verify-ssl          --version
  --debug                  --output
  ```
+ Enter a parameter and press {{Tab}} to display a suggested list of resource values. This feature is available only in the AWS CLI version 2.

  ```
  $ aws dynamodb delete-table --table-name {{TAB}}
  Table 1                  Table 2                  Table 3
  ```

## Configuring command completion on Linux or macOS

<a name="cli-command-completion-linux"></a>

To configure command completion on Linux or macOS, you must know the name of the shell you're using and the location of the aws_completer script.

Note
Command completion is automatically configured and enabled by default on Amazon EC2 instances that run Amazon Linux.

Topics
+ Confirm the completer's folder is in your path
+ Enable command completion
+ Verify command completion
