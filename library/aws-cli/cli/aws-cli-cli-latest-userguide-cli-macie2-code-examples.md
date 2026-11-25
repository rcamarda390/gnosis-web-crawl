---
title: "Macie examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_macie2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Macie examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-macie2-code-examples-2.md
---

# Macie examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_macie2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Macie examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Macie.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## describe-buckets

<a name="macie2_DescribeBuckets_cli_topic"></a>

The following code example shows how to use describe-buckets.

AWS CLI
To query data about one or more S3 buckets that Amazon Macie monitors and analyzes for your account
The following describe-buckets example queries metadata for all S3 buckets whose names begin with amzn-s3-demo-bucket and are in the current AWS Region.

```
aws macie2 describe-buckets \
    --criteria '{{{"bucketName":{"prefix":"amzn-s3-demo-bucket"}}}}'
```
Output:
