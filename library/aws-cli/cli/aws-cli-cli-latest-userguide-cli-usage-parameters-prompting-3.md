---
title: "Enabling and using command prompts in the AWS CLI: Auto-prompt modes"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-prompting.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Enabling and using command prompts in the AWS CLI: Auto-prompt modes."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-prompting.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-prompting-2.md
---

# Enabling and using command prompts in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-prompting.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Enabling and using command prompts in the AWS CLI: Auto-prompt modes.

## Auto-prompt modes

<a name="cli-usage-auto-prompt-modes"></a>

Auto-prompt for the AWS CLI version 2 has 2 modes that can be configured:
+ Full mode: Uses auto-prompt each time you attempt to run an aws command, whether you manually call it using the --cli-auto-prompt parameter or permanently enabled it. This includes pressing ENTER after both a complete command or incomplete command.
+ Partial mode: Uses auto-prompt if a command is incomplete or cannot be run due to client-side validation errors. This mode is particular useful if you have pre-existing scripts, runbooks, or you only want to be auto-prompted for commands you are unfamiliar with rather than prompted on every command.

## Configure auto-prompt

<a name="cli-usage-auto-prompt-configure"></a>

To configure auto-prompt you can use the following methods in order of precedence:
+ Command line options enable or disable auto-prompt for a single command. Use --cli-auto-prompt to call auto-prompt and --no-cli-auto-prompt to disable auto-prompt.
+ Environment variables use the aws\_cli\_auto\_prompt variable.
+ Shared config files use the cli\_auto\_prompt setting.
