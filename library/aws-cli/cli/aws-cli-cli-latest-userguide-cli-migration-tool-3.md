---
title: "Using AWS CLI v1-to-v2 Migration Tool to upgrade AWS CLI version 1 to AWS CLI version 2: Text-based Analysis"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-migration-tool.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using AWS CLI v1-to-v2 Migration Tool to upgrade AWS CLI version 1 to AWS CLI version 2: Text-based Analysis."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-migration-tool.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-migration-tool-2.md
---

# Using AWS CLI v1-to-v2 Migration Tool to upgrade AWS CLI version 1 to AWS CLI version 2

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-migration-tool.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using AWS CLI v1-to-v2 Migration Tool to upgrade AWS CLI version 1 to AWS CLI version 2: Text-based Analysis.

## Text-based Analysis

<a name="migration-tool-limitations-static-linter"></a>

The migration tool analyzes your script without running it. This limits how it detects AWS CLI commands for breaking changes. The migration tool can only examine the text of an AWS CLI command. It cannot detect issues that arise at runtime, such as storing deprecated parameters in a variable instead of passing them directly to the AWS CLI.

## Unsupported Breaking Change Detection

<a name="migration-tool-limitations-unsupported-changes"></a>

The extent of support for breaking changes in the migration tool is summarized in the following table.

## Unsupported Breaking Change Detection (cont. 1)

| Breaking change | Detection supported | Auto-fix supported |
| --- | --- | --- |
| [Environment variable added to set text file encoding](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | No | No |
| [Binary parameters are passed as base64-encoded strings by default](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | Yes |
| [Improved Amazon S3 handling of file properties and tags for multipart copies](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | Yes |
| [No automatic retrieval of http:// or https:// URLs for parameters](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | No | No |
| [Pager used for all output by default](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | Yes |
| [Timestamp output values are standardized to ISO 8601 format](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | No | No |
| [Improved handling of CloudFormation deployments that result in no changes](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | Yes |
| [Changed default behavior for Regional Amazon S3 endpoint for us-east-1 Region](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | No | No |
| [Changed default behavior for Regional AWS STS endpoints](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | No | No |
| [ecr get-login removed and replaced with ecr get-login-password](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | No |
| [AWS CLI version 2 support for plugins is changing](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | No | No |
| [Hidden alias support removed](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | Yes |
| [The api_versions configuration file setting is not supported](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | No | No |
| [AWS CLI version 2 uses only Signature v4 to authenticate Amazon S3 requests](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | No | No |

## Unsupported Breaking Change Detection (cont. 2)

| Breaking change | Detection supported | Auto-fix supported |
| --- | --- | --- |
| [AWS CLI version 2 is more consistent with paging parameters](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Yes | No |
| [AWS CLI version 2 provides more consistent return codes across all commands](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | No | No |
