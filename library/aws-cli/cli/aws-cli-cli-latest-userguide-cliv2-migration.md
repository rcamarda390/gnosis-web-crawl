---
title: "Migration guide for the AWS CLI version 2"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Migration guide for the AWS CLI version 2."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-2.md
---

# Migration guide for the AWS CLI version 2

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migration guide for the AWS CLI version 2.

This section contains instructions for updating the AWS CLI version 1 to AWS CLI version 2. The AWS CLI version 2 builds on AWS CLI version 1 and includes features and enhancements based on community feedback. The AWS CLI version 2 is the most recent major version of the AWS CLI and supports all of the latest features. Some features that were introduced in version 2 are not backported to version 1 and you must upgrade to access those features.

To prevent unexpected issues, before you migrate to version 2, [learn about the differences between the versions](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md). The AWS CLI version 2 includes new features and changes that might require you to update your scripts or commands for backwards compatibility.

AWS CLI versions 1 and 2 use the same aws command name. If you have both versions installed, your computer uses the first one found in your search path. This could result in your aws command name calling your old AWS CLI version, even when you have the new one installed.

To update to the AWS CLI version 2, follow one of the below instructions:
+ If you previously installed AWS CLI version 1, follow the instructions in [Installing AWS CLI version 2 from AWS CLI version 1](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-instructions.md).
+ If you have not previously installed AWS CLI version 1, follow the instructions in [Getting started with the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-getting-started.md).

## Using AWS CLI Migration Tools to Mitigate Breakage

<a name="using-migration-tools"></a>

There are changes in behavior between AWS CLI version 1 and AWS CLI version 2 that might require you to update your scripts or commands. Upgrading to AWS CLI version 2 without verifying that your existing scripts are safely migrated risks encountering unexpected effects when running the scripts with AWS CLI version 2, such as making unintended changes to the resources on your AWS accounts.

There are two AWS-owned tools that you can use to guide your migration. Regardless of which tool you use, we recommend that you reference [Breaking changes between AWS CLI version 1 and AWS CLI version 2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) in the [New features and changes in the AWS CLI version 2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) guide.

## Upgrade Debug Mode

<a name="cliv2-migration-upgrade-debug-mode"></a>

Upgrade debug mode is a feature in AWS CLI version 1 that is available in versions 1.44.0 and higher. When this feature is enabled, each AWS CLI command that you execute is checked to determine if it is likely to have different behavior in AWS CLI version 2, assuming the execution environment stays the same. If an executed command would have different behavior in AWS CLI version 2, a warning will be shown alongside the command output with suggested actions that can be taken to preserve AWS CLI version 1 behavior in AWS CLI version 2.

The main reason to use upgrade debug mode to guide your migration is that it has high coverage for detecting whether commands will face a change of behavior. In total, 15 out of the 16 breaking changes described in [Breaking changes between AWS CLI version 1 and AWS CLI version 2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) can be detected with upgrade debug mode—see [Limitations](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-upgrade-debug-mode.md) in [Using upgrade debug mode to upgrade AWS CLI version 1 to AWS CLI version 2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-upgrade-debug-mode.md) for the limitations of this feature. On the other hand, the main downside of using upgrade debug mode is that its output is only relevant within its execution environment; if any AWS CLI configuration settings change in the environment after migrating to AWS CLI version 2, breaking changes may still occur, and you should re-verify using upgrade debug mode in the updated environment.
