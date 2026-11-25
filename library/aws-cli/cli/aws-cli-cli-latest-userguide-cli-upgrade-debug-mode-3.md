---
title: "Using upgrade debug mode to upgrade AWS CLI version 1 to AWS CLI version 2: How it works (cont. 4)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-upgrade-debug-mode.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using upgrade debug mode to upgrade AWS CLI version 1 to AWS CLI version 2: How it works (cont. 4)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-upgrade-debug-mode.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-upgrade-debug-mode-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-upgrade-debug-mode-4.md
---

# Using upgrade debug mode to upgrade AWS CLI version 1 to AWS CLI version 2

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-upgrade-debug-mode.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using upgrade debug mode to upgrade AWS CLI version 1 to AWS CLI version 2: How it works (cont. 4).

## How it works (cont. 4)

| Breaking change | On v1, migrate to v2 behavior | On v2, retain v1 behavior |
| --- | --- | --- |
| [The api_versions configuration file setting is not supported](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Migrate and test your usage of older API versions to the latest API version, and remove [api\_versions](https://docs.aws.amazon.com/cli/v1/userguide/cli-configure-files.html#cli-config-api_versions) from your configuration settings. | N/A. Impossible to retain version 1 behavior in version 2. |
| [AWS CLI version 2 uses only Signature v4 to authenticate Amazon S3 requests](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Specify the Signature Version to version 4 (see [Specifying the Signature Version in request authentication)](https://docs.aws.amazon.com/AmazonS3/latest/API/specify-signature-version.html). | N/A. Impossible to retain version 1 behavior in version 2. |
| [AWS CLI version 2 is more consistent with paging parameters](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Move the pagination parameters in the input JSON parameter to the command itself. | Remove the pagination parameters from the input JSON parameter. |
| [AWS CLI version 2 provides more consistent return codes across all commands](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | N/A. Cannot migrate to version 2 behavior in version 1. | N/A. Impossible to retain version 1 behavior in version 2. |
| [AWS CLI version 2 uses CRC64NVME checksums by default for high-level Amazon S3 uploads](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | (1.37.0 or later) Use --checksum-algorithm CRC64NVME command line option. (CRT required). | (2.23.0 or later) Use --checksum-algorithm CRC32 command line option. |

## Limitations

<a name="upgrade-mode-limitations"></a>

We strongly recommend customers review our [Breaking changes between AWS CLI version 1 and AWS CLI version 2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md).

## Unsupported Breaking Change Detection

<a name="upgrade-mode-limitations-unsupported-changes"></a>

The upgrade debug mode feature supports every breaking change except that [AWS CLI version 2 provides more consistent return codes across all commands](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md). This mode cannot account for how you use the error codes returned by the AWS CLI downstream.

## Conditional Breaking Change Detection

<a name="upgrade-mode-limitations-condiditional-changes"></a>

Detection of [Timestamp output values are standardized to ISO 8601 format](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) is the only case where detection depends on the state of the AWS account, and may be subject to breaking changes if the account resources are updated later. If no timestamps are included in the API response from the service, no detections will be made for this breaking change.

If you rely on the timestamp format returned by AWS CLI commands and have not already configured the AWS CLI to use ISO 8601, take extra precaution to ensure your processing of the timestamp will not break after upgrading to version 2.
