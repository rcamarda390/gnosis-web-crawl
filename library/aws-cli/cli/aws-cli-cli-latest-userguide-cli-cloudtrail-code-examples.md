---
title: "CloudTrail examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudtrail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudTrail examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudtrail-code-examples-2.md
---

# CloudTrail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudtrail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudTrail examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with CloudTrail.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## add-tags

<a name="cloudtrail_AddTags_cli_topic"></a>

The following code example shows how to use add-tags.

AWS CLI
To add tags to trail
The following add-tags example adds tags for Trail1.

```
aws cloudtrail add-tags \
    --resource-id {{arn:aws:cloudtrail:us-west-2:123456789012:trail/Trail1}} \
    --tags-list {{Key=name,Value=Alice}} {{Key=location,Value=us}}
```
This command produces no output.
For more information, see [Managing trails with the AWS CLI](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-additional-cli-commands.html#cloudtrail-additional-cli-commands-add-tag) in the *AWS CloudTrail User Guide*.
+  For API details, see [AddTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudtrail/add-tags.html) in *AWS CLI Command Reference*.

## create-trail

<a name="cloudtrail_CreateTrail_cli_topic"></a>

The following code example shows how to use create-trail.

AWS CLI
To create a trail
The following create-trail example creates a multi-region trail named Trail1 and specifies an S3 bucket.

```
aws cloudtrail create-trail \
    --name {{Trail1}} \
    --s3-bucket-name {{amzn-s3-demo-bucket}} \
    --is-multi-region-trail
```
Output:

```
{
    "IncludeGlobalServiceEvents": true,
    "Name": "Trail1",
    "TrailARN": "arn:aws:cloudtrail:us-west-2:123456789012:trail/Trail1",
    "LogFileValidationEnabled": false,
    "IsMultiRegionTrail": true,
    "S3BucketName": "amzn-s3-demo-bucket"
}
```
For more information, see [Using the create-trail command to create a trail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-create-and-update-a-trail-by-using-the-aws-cli-create-trail.html) in the *AWS CloudTrail User Guide*.
+  For API details, see [CreateTrail](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudtrail/create-trail.html) in *AWS CLI Command Reference*.

## delete-trail

<a name="cloudtrail_DeleteTrail_cli_topic"></a>

The following code example shows how to use delete-trail.

AWS CLI
To delete a trail
The following delete-trail example deletes a trail named Trail1.

```
aws cloudtrail delete-trail \
    --name {{Trail1}}
```
This command produces no output.
For more information, see [Managing trails with the AWS CLI](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-additional-cli-commands.html#cloudtrail-delete-trail-cli) in the *AWS CloudTrail User Guide*.
+  For API details, see [DeleteTrail](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudtrail/delete-trail.html) in *AWS CLI Command Reference*.
