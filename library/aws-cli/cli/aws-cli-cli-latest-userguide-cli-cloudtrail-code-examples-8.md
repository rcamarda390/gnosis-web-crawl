---
title: "CloudTrail examples using AWS CLI: update-trail"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudtrail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudTrail examples using AWS CLI: update-trail."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudtrail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudtrail-code-examples-7.md
---

# CloudTrail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudtrail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudTrail examples using AWS CLI: update-trail.

## update-trail

<a name="cloudtrail_UpdateTrail_cli_topic"></a>

The following code example shows how to use update-trail.

AWS CLI
To update a trail
The following update-trail example updates a trail to use an existing bucket for log delivery.

```
aws cloudtrail update-trail \
    --name {{Trail1}} \
    --s3-bucket-name {{amzn-s3-demo-bucket}}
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
For more information, see [Using the update-trail command to update a trail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-create-and-update-a-trail-by-using-the-aws-cli-update-trail.html) in the *AWS CloudTrail User Guide*.
+  For API details, see [UpdateTrail](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudtrail/update-trail.html) in *AWS CLI Command Reference*.

## validate-logs

<a name="cloudtrail_ValidateLogs_cli_topic"></a>

The following code example shows how to use validate-logs.

AWS CLI
To validate a log file
The following validate-logs example validates the logs for Trail1.

```
aws cloudtrail validate-logs \
    --trail-arn {{arn:aws:cloudtrail:us-west-2:123456789012:trail/Trail1}} \
    --start-time {{20160129T19:00:00Z}}
```
Output:

```
Validating log files for trail arn:aws:cloudtrail:us-west-2:123456789012:trail/Trail1 between 2016-01-29T19:00:00Z and 2016-01-29T22:15:43Z
Results requested for 2016-01-29T19:00:00Z to 2016-01-29T22:15:43Z
Results found for 2016-01-29T19:24:57Z to 2016-01-29T21:24:57Z:
3/3 digest files valid
15/15 log files valid
```
For more information, see [Validating CloudTrail log file integrity with the AWS CLI](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-log-file-validation-cli.html) in the *AWS CloudTrail User Guide*.
+  For API details, see [ValidateLogs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudtrail/validate-logs.html) in *AWS CLI Command Reference*.
