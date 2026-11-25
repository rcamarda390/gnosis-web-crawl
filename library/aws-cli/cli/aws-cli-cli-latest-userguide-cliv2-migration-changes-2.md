---
title: "New features and changes in the AWS CLI version 2: AWS CLI version 2 new features (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use New features and changes in the AWS CLI version 2: AWS CLI version 2 new features (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes-3.md
---

# New features and changes in the AWS CLI version 2

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use New features and changes in the AWS CLI version 2: AWS CLI version 2 new features (cont. 1).

## AWS CLI version 2 new features (cont. 1)

[aws configure import](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md)
Import .csv credentials generated from the AWS Management Console. A .csv file is imported with the profile name matching the IAM user name.

[aws configure list-profiles](https://docs.aws.amazon.com/cli/latest/reference/configure/list-profiles.html)
Lists the names of all profiles you have configured.

[YAML stream output format](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-output-format.md)
The yaml and yaml-stream format takes advantage of the [YAML](https://yaml.org) format while providing more responsive viewing of large datasets by streaming the data to you. You can start viewing and using YAML data before the entire query downloads.

[New high-level ddb commands for DynamoDB](https://docs.aws.amazon.com/cli/latest/reference/ddb/index.html)
The AWS CLI version 2 has the high-level Amazon DynamoDB commands [ddb put](https://docs.aws.amazon.com/cli/latest/reference/api/latest/reference/ddb/put.html) and [ddb select](https://docs.aws.amazon.com/cli/latest/reference/api/latest/reference/ddb/select.html). These commands provide a simplified interface for putting items in DynamoDB tables and searching in a DynamoDB table or index.

[aws logs tail](https://docs.aws.amazon.com/cli/latest/reference/logs/tail.html)
The AWS CLI version 2 has a custom aws logs tail command that tails the logs for an Amazon CloudWatch Logs group. By default, the command returns logs from all associated CloudWatch Logs streams during the past ten minutes.

[Added metadata support for high-level s3 commands](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-s3-commands.md)
The AWS CLI version 2 adds the --copy-props parameter to the high-level s3 commands. With this parameter, you can configure additional metadata and tags for Amazon Simple Storage Service (Amazon S3).

## AWS CLI version 2 new features (cont. 2)

[AWS_REGION](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md)
The AWS CLI version 2 has an AWS SDK-compatible environment variable called AWS_REGION. This variable specifies the AWS Region to send requests to. It overrides the AWS_DEFAULT_REGION environment variable, which is only applicable in the AWS CLI.
