---
title: "Migration guide for the AWS CLI version 2: Choosing Between Upgrade Debug Mode and AWS CLI v1-to-v2 Migration Tool (cont"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Migration guide for the AWS CLI version 2: Choosing Between Upgrade Debug Mode and AWS CLI v1-to-v2 Migration Tool (cont."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-2.md
---

# Migration guide for the AWS CLI version 2

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migration guide for the AWS CLI version 2: Choosing Between Upgrade Debug Mode and AWS CLI v1-to-v2 Migration Tool (cont.

## Choosing Between Upgrade Debug Mode and AWS CLI v1-to-v2 Migration Tool (cont. 1)

| Breaking change | Detected by upgrade debug mode | Detected by AWS CLI v1-to-v2 Migration Tool |
| --- | --- | --- |
| [Environment variable added to set text file encoding](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | No |
| [Binary parameters are passed as base64-encoded strings by default](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | Yes |
| [Improved Amazon S3 handling of file properties and tags for multipart copies](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | Yes |
| [No automatic retrieval of http:// or https:// URLs for parameters](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | No |
| [Pager used for all output by default](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | Yes |
| [Timestamp output values are standardized to ISO 8601 format](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | No |
| [Improved handling of CloudFormation deployments that result in no changes](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | Yes |
| [Changed default behavior for Regional Amazon S3 endpoint for us-east-1 Region](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | No |
| [Changed default behavior for Regional AWS STS endpoints](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | No |
| [ecr get-login removed and replaced with ecr get-login-password](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | Yes |
| [AWS CLI version 2 support for plugins is changing](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | No |
| [Hidden alias support removed](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | Yes |
| [The api_versions configuration file setting is not supported](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | No |

## Choosing Between Upgrade Debug Mode and AWS CLI v1-to-v2 Migration Tool (cont. 2)

| Breaking change | Detected by upgrade debug mode | Detected by AWS CLI v1-to-v2 Migration Tool |
| --- | --- | --- |
| [AWS CLI version 2 uses only Signature v4 to authenticate Amazon S3 requests](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | No |
| [AWS CLI version 2 is more consistent with paging parameters](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | Yes |
| [AWS CLI version 2 provides more consistent return codes across all commands](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | No | No |
| [AWS CLI version 2 uses CRC64NVME checksums by default for high-level Amazon S3 uploads](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | No |

## Additional topics in this section

<a name="migrate-topics"></a>
+ [New features and changes in the AWS CLI version 2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md)
+ [Installing AWS CLI version 2 from AWS CLI version 1](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-instructions.md)
+ [Using upgrade debug mode to upgrade AWS CLI version 1 to AWS CLI version 2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-upgrade-debug-mode.md)
+ [Using AWS CLI v1-to-v2 Migration Tool to upgrade AWS CLI version 1 to AWS CLI version 2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-migration-tool.md)
