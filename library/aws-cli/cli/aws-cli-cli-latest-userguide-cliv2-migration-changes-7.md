---
title: "New features and changes in the AWS CLI version 2: AWS CLI version 2 is more consistent with paging parameters"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use New features and changes in the AWS CLI version 2: AWS CLI version 2 is more consistent with paging parameters."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes-6.md
---

# New features and changes in the AWS CLI version 2

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use New features and changes in the AWS CLI version 2: AWS CLI version 2 is more consistent with paging parameters.

## AWS CLI version 2 is more consistent with paging parameters

<a name="cliv2-migration-skeleton-paging"></a>

In the AWS CLI version 1, if you specify pagination parameters on the command line, then automatic pagination is turned off as expected. However, when you specify pagination parameters by using a file with the ‐‐cli-input-json parameter, automatic pagination was not turned off, which could result in unexpected output. The AWS CLI version 2 turns off automatic pagination regardless of how you provide the parameters.

## AWS CLI version 2 provides more consistent return codes across all commands

<a name="cliv2-migration-return-codes"></a>

The AWS CLI version 2 is more consistent across all commands and properly returns an appropriate exit code compared to the AWS CLI version 1. We also added exit codes 252, 253, and 254. For more information on exit codes, see [Command line return codes in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-returncodes.md).

If you have a dependency on how the AWS CLI version 1 uses return code values, we recommend checking the exit codes to make sure that you're getting the values you expect.

## AWS CLI version 2 uses CRC64NVME checksums by default for high-level Amazon S3 uploads

<a name="cliv2-migration-checksums"></a>

In AWS CLI version 1 versions 1.37.0 or later, for commands in the aws s3 namespace that upload a file to an Amazon S3 bucket, the AWS CLI version 1 will automatically calculate a Cyclic Redundancy Check 32 (CRC32) checksum by default and include it in the request. Amazon S3 will store this checksum in the object metadata.

By default, the corresponding commands in AWS CLI version 2 versions 2.23.0 or later, will instead use Cyclic Redundancy Check 64 (CRC64NVME) checksums. To change the checksum algorithm for s3 commands, use the --checksum-algorithm parameter.

AWS CLI version 1 versions prior to 1.37.0 compute MD5 or SHA256 checksums for data integrity during uploads, but neither gets stored in the object metadata.

For more information, see [AWS CLI version 2 Amazon S3 FAQ ](https://docs.aws.amazon.com/cli/latest/topic/s3-faq.html).
