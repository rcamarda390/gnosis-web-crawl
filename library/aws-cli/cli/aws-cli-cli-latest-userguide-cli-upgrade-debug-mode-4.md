---
title: "Using upgrade debug mode to upgrade AWS CLI version 1 to AWS CLI version 2: Unresolvable Breaking Change Detection"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-upgrade-debug-mode.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using upgrade debug mode to upgrade AWS CLI version 1 to AWS CLI version 2: Unresolvable Breaking Change Detection."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-upgrade-debug-mode.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-upgrade-debug-mode-3.md
---

# Using upgrade debug mode to upgrade AWS CLI version 1 to AWS CLI version 2

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-upgrade-debug-mode.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using upgrade debug mode to upgrade AWS CLI version 1 to AWS CLI version 2: Unresolvable Breaking Change Detection.

## Unresolvable Breaking Change Detection

<a name="upgrade-mode-limitations-unresolvable-changes"></a>

Some warnings output by upgrade debug mode cannot be resolved by modifying the command or environment. The following cases are cases where warnings would always be output by upgrade debug mode as long as you use the corresponding feature:
+ [AWS CLI version 2 support for plugins is changing](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) - if you rely on plugins in your [configuration file](https://docs.aws.amazon.com/cli/v1/userguide/cli-configure-files.html), the upgrade debug mode will always output a warning that cannot be resolved. This mode cannot guarantee whether any of your plugins will work in AWS CLI version 2.
+ [Improved Amazon S3 handling of file properties and tags for multipart copies](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) - if aws s3 is used to perform a bucket-to-bucket Amazon Amazon S3 copy, the upgrade debug mode will always output a warning that cannot be resolved.

## False detections

<a name="upgrade-mode-limitations-false-detections"></a>

Warnings output by the upgrade debug mode do not guarantee that breaking changes will be faced after upgrading to AWS CLI v2. Below are cases where warnings would be output by upgrade debug mode, despite there being no breaking change introduced in AWS CLI v2:
+ [Environment variable added to set text file encoding](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) - if the PYTHONUTF8 or PYTHONIOENCODING environment variables are specified to set the text file encoding, and the specified encoding already matches the installed locale, the warning might be a false detection since debug mode does not check if the encoding matches the installed locale.
+ [Improved Amazon S3 handling of file properties and tags for multipart copies](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) - if aws s3 is used to perform a bucket-to-bucket Amazon Amazon S3 copy, and the copy is not multipart due to the source object being under the [multipart threshold size](https://docs.aws.amazon.com/cli/latest/topic/s3-config.html#multipart-threshold), a false detection will be output.
+ [Timestamp output values are standardized to ISO 8601 format](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) - if the cli\_timestamp\_format configuration setting is set to wire (default), and a timestamp in ISO 8601 format is returned by the service.
+ [Improved handling of CloudFormation deployments that result in no changes](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) - if the --fail-on-empty-changeset flag is used with the aws cloudformation deploy command, and the resulting changeset is empty, a false detection will be output. Also, if the changeset is non-empty, and --no-fail-on-empty-changeset is not used, a false detection will be output.

## False detections (cont. 1)

+ [Changed default behavior for Regional Amazon S3 endpoint for us-east-1 Region](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) - if aws s3 or aws s3api is used to perform an Amazon Amazon S3 operation, and the region is configured to us-east-1, and the s3.us_east_1_regional_endpoint configuration is not configured to regional, and the global Amazon S3 endpoint is used for the request due to the [endpoint configuration settings](https://docs.aws.amazon.com/cli/v1/userguide/cli-configure-endpoints.html#endpoints-precedence), then the warning might be a false detection, since debug mode does not check configured endpoint settings.

## Configure upgrade debug mode

<a name="upgrade-mode-configure"></a>

You can enable or disable upgrade debug mode using the following methods, listed in order of precedence:
+ Command line options enable or disable upgrade debug mode for a single command. Use [--v2-debug](https://docs.aws.amazon.com/cli//latest/userguide/cli-configure-options.html#cli-configure-options-v2-debug) to use upgrade debug mode.
+ Environment variables use the [AWS\_CLI\_UPGRADE\_DEBUG\_MODE](https://docs.aws.amazon.com/cli//latest/userguide/cli-configure-envvars.html#envvars-list-aws_cli_upgrade_debug_mode) variable.
