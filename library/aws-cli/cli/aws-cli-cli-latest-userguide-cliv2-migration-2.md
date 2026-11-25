---
title: "Migration guide for the AWS CLI version 2: AWS CLI v1-to-v2 Migration Tool"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Migration guide for the AWS CLI version 2: AWS CLI v1-to-v2 Migration Tool."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-3.md
---

# Migration guide for the AWS CLI version 2

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migration guide for the AWS CLI version 2: AWS CLI v1-to-v2 Migration Tool.

## AWS CLI v1-to-v2 Migration Tool

<a name="cliv2-migration-migration-tool"></a>

The AWS CLI v1-to-v2 Migration Tool is a standalone tool that can be used with Python 3.9 and higher. This tool is a static linter that runs independently of the AWS CLI. It lints bash scripts containing AWS CLI version 1 commands that may have different behavior in AWS CLI version 2. For most commands that it detects as likely to have different behavior in AWS CLI version 2, it can automatically update the command within the script to preserve AWS CLI version 1 behavior in AWS CLI version 2.

The main reason to use the AWS CLI v1-to-v2 Migration Tool to guide your migration is that it can automatically update your scripts to preserve AWS CLI version 1 behavior in AWS CLI version 2, saving you time and effort in making the updates yourself. On the other hand, the main downside to using the migration tool is that it has lower coverage for detecting whether commands will face a change of behavior. Being a static tool, it does not check for changes in behavior that is determined at runtime.

## Choosing Between Upgrade Debug Mode and AWS CLI v1-to-v2 Migration Tool

<a name="cliv2-migration-choosing-migration-tool"></a>

The following table highlights the main differences between upgrade debug mode and the AWS CLI v1-to-v2 Migration Tool, and can be used to help guide you to choosing the right tool for your use case.

| Upgrade debug mode | AWS CLI v1-to-v2 Migration Tool |
| --- | --- |
| Detects 15 out of the 16 breaking changes between AWS CLI version 1 and AWS CLI version 2. | Detects 7 out of the 16 breaking changes between AWS CLI version 1 and AWS CLI version 2. |
| Compatible with any terminal program that can run the AWS CLI. | Only supports linting bash scripts. |
| Requires AWS CLI version 1, version 1.44.0 or higher. | Runs independently of the AWS CLI; it does not require the AWS CLI to be installed. |
| Manual fixes must be made to preserve AWS CLI version 1 behavior in AWS CLI version 2. | Automatically fixes most AWS CLI version 1 commands that it detects as likely to have different behavior in AWS CLI version 2. |
| Detections and suggested fixes are only relevant to the execution environment (i.e. AWS CLI configuration) that it is executed in. | Detections and suggested fixes are independent of the environment. |
| Requires executing each AWS CLI command under test for change of behavior. | Does not require executing any AWS CLI commands. Only needs to be executed once per bash script. |
| Has exactly 5 known cases where it will output false positive detections. | Has exactly 3 known cases where it will output false positive detections. |

The following table shows which of the [Breaking changes between AWS CLI version 1 and AWS CLI version 2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) are supported in each of the two migration tools.
