---
title: "CloudTrail examples using AWS CLI: describe-trails"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudtrail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudTrail examples using AWS CLI: describe-trails."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudtrail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudtrail-code-examples-3.md
---

# CloudTrail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudtrail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudTrail examples using AWS CLI: describe-trails.

## describe-trails

<a name="cloudtrail_DescribeTrails_cli_topic"></a>

The following code example shows how to use describe-trails.

AWS CLI
To describe a trail
The following describe-trails example returns the settings for Trail1 and Trail2.

```
aws cloudtrail describe-trails \
    --trail-name-list {{Trail1}} {{Trail2}}
```
Output:

```
{
    "trailList": [
        {
            "IncludeGlobalServiceEvents": true,
            "Name": "Trail1",
            "TrailARN": "arn:aws:cloudtrail:us-west-2:123456789012:trail/Trail1",
            "LogFileValidationEnabled": false,
            "IsMultiRegionTrail": false,
            "S3BucketName": "amzn-s3-demo-bucket",
            "CloudWatchLogsRoleArn": "arn:aws:iam::123456789012:role/CloudTrail_CloudWatchLogs_Role",
            "CloudWatchLogsLogGroupArn": "arn:aws:logs:us-west-2:123456789012:log-group:CloudTrail:*",
            "SnsTopicName": "my-topic",
            "HomeRegion": "us-west-2"
        },
        {
            "IncludeGlobalServiceEvents": true,
            "Name": "Trail2",
            "S3KeyPrefix": "my-prefix",
            "TrailARN": "arn:aws:cloudtrail:us-west-2:123456789012:trail/Trail2",
            "LogFileValidationEnabled": false,
            "IsMultiRegionTrail": false,
            "S3BucketName": "amzn-s3-demo-bucket2",
            "KmsKeyId": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "HomeRegion": "us-west-2"
        }
    ]
}
```
For more information, see [Managing trails with the AWS CLI](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-additional-cli-commands.html) in the *AWS CloudTrail User Guide*.
+  For API details, see [DescribeTrails](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudtrail/describe-trails.html) in *AWS CLI Command Reference*.

## get-event-selectors

<a name="cloudtrail_GetEventSelectors_cli_topic"></a>

The following code example shows how to use get-event-selectors.

AWS CLI
To view the event selector settings for a trail
The following get-event-selectors example returns the settings for Trail1.

```
aws cloudtrail get-event-selectors \
    --trail-name {{Trail1}}
```
Output:

```
{
    "EventSelectors": [
        {
            "IncludeManagementEvents": true,
            "DataResources": [],
            "ReadWriteType": "All"
        }
    ],
    "TrailARN": "arn:aws:cloudtrail:us-west-2:123456789012:trail/Trail1"
}
```
For more information, see [Logging management events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-management-events-with-cloudtrail.html) in the *AWS CloudTrail User Guide*.
+  For API details, see [GetEventSelectors](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudtrail/get-event-selectors.html) in *AWS CLI Command Reference*.

## get-trail-status

<a name="cloudtrail_GetTrailStatus_cli_topic"></a>

The following code example shows how to use get-trail-status.

AWS CLI
To get the status of a trail
The following get-trail-status example returns the delivery and logging details for Trail1.

```
aws cloudtrail get-trail-status \
    --name {{Trail1}}
```
Output:

```
{
    "LatestNotificationTime": 1454022144.869,
    "LatestNotificationAttemptSucceeded": "2016-01-28T23:02:24Z",
    "LatestDeliveryAttemptTime": "2016-01-28T23:02:24Z",
    "LatestDeliveryTime": 1454022144.869,
    "TimeLoggingStarted": "2015-11-06T18:36:38Z",
    "LatestDeliveryAttemptSucceeded": "2016-01-28T23:02:24Z",
    "IsLogging": true,
    "LatestCloudWatchLogsDeliveryTime": 1454022144.918,
    "StartLoggingTime": 1446834998.695,
    "StopLoggingTime": 1446834996.933,
    "LatestNotificationAttemptTime": "2016-01-28T23:02:24Z",
    "TimeLoggingStopped": "2015-11-06T18:36:36Z"
}
```
For more information, see [Managing trails with the AWS CLI](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-additional-cli-commands.html) in the *AWS CloudTrail User Guide*.
+  For API details, see [GetTrailStatus](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudtrail/get-trail-status.html) in *AWS CLI Command Reference*.
