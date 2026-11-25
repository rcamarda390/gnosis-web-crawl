---
title: "CloudWatch examples using AWS CLI: tag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudwatch_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch examples using AWS CLI: tag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-code-examples-15.md
---

# CloudWatch examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudwatch_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch examples using AWS CLI: tag-resource.

## tag-resource

<a name="cloudwatch_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To add one or more tags to the specified resource
The following tag-resource example adds 2 tags to the cloudwatch alarm named demo in the specified account.

```
aws cloudwatch tag-resource \
    --resource-arn {{arn:aws:cloudwatch:us-west-2:123456789012:alarm:demo}} \
    --tags {{Key=stack,Value=Production}} {{Key=team,Value=Devops}}
```
This command produces no output.
For more information, see [Tagging your Amazon CloudWatch resources](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Tagging.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudwatch/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="cloudwatch_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove one or more tags from the specified resource
The following untag-resource example removes 2 tags from the cloudwatch alarm named demo in the specified account.

```
aws cloudwatch untag-resource \
    --resource-arn {{arn:aws:cloudwatch:us-west-2:123456789012:alarm:demo}} \
    --tag-keys {{stack}} {{team}}
```
This command produces no output.
For more information, see [Tagging your Amazon CloudWatch resources](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Tagging.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudwatch/untag-resource.html) in *AWS CLI Command Reference*.
