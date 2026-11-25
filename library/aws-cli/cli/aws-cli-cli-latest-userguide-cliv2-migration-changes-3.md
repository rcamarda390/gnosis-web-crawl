---
title: "New features and changes in the AWS CLI version 2: Breaking changes between AWS CLI version 1 and AWS CLI version 2"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use New features and changes in the AWS CLI version 2: Breaking changes between AWS CLI version 1 and AWS CLI version 2."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes-4.md
---

# New features and changes in the AWS CLI version 2

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use New features and changes in the AWS CLI version 2: Breaking changes between AWS CLI version 1 and AWS CLI version 2.

## Breaking changes between AWS CLI version 1 and AWS CLI version 2

<a name="cliv2-migration-changes-breaking"></a>

This sections describes all of the changes in behavior between AWS CLI version 1 and AWS CLI version 2. These changes might require you to update your scripts or commands to get the same behavior in version 2 as you did in version 1.

Topics
+ Environment variable added to set text file encoding
+ Binary parameters are passed as base64-encoded strings by default
+ Improved Amazon S3 handling of file properties and tags for multipart copies
+ No automatic retrieval of http:// or https:// URLs for parameters
+ Pager used for all output by default
+ Timestamp output values are standardized to ISO 8601 format
+ Improved handling of CloudFormation deployments that result in no changes
+ Changed default behavior for Regional Amazon S3 endpoint for us-east-1 Region
+ Changed default behavior for Regional AWS STS endpoints
+ ecr get-login removed and replaced with ecr get-login-password
+ AWS CLI version 2 support for plugins is changing
+ Hidden alias support removed
+ The api_versions configuration file setting is not supported
+ AWS CLI version 2 uses only Signature v4 to authenticate Amazon S3 requests
+ AWS CLI version 2 is more consistent with paging parameters
+ AWS CLI version 2 provides more consistent return codes across all commands
+ AWS CLI version 2 uses CRC64NVME checksums by default for high-level Amazon S3 uploads

## Environment variable added to set text file encoding

<a name="cliv2-migration-encodingenvvar"></a>

 By default, text files for [Blob](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-types.md) use the same encoding as the installed locale. Because the AWS CLI version 2 uses an embedded version of Python, the PYTHONUTF8 and PYTHONIOENCODING environment variables are not supported. To set encoding for text files to be different from the locale, use the AWS_CLI_FILE_ENCODING environment variable. The following example sets the AWS CLI to open text files using UTF-8 on Windows.

```
AWS_CLI_FILE_ENCODING=UTF-8
```

For more information, see [Configuring environment variables for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md) .

## Binary parameters are passed as base64-encoded strings by default

<a name="cliv2-migration-binaryparam"></a>

In the AWS CLI, some commands required [base64](https://wikipedia.org/wiki/Base64)-encoded strings, while others required UTF-8-encoded byte strings. In the AWS CLI version 1, passing data between two encoded string types often required some intermediate processing. The AWS CLI version 2 makes handling binary parameters more consistent, which helps pass values from one command to another more reliably.

By default, the AWS CLI version 2 passes all binary input and binary output parameters as the base64-encoded string blobs (binary large object). For more information, see [Blob](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-types.md).

To revert to the AWS CLI version 1 behavior, use the cli\_binary\_format file configuration or the --cli-binary-format parameter.
