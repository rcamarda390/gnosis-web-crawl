---
title: "Amazon S3 examples using AWS CLI: get-bucket-location"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: get-bucket-location."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-14.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: get-bucket-location.

## get-bucket-location

<a name="s3_GetBucketLocation_cli_topic"></a>

The following code example shows how to use get-bucket-location.

AWS CLI
To retrieve the location constraint of a bucket
The following get-bucket-location example retrieves the location constraint for a bucket named amzn-s3-demo-bucket, if a constraint exists.

```
aws s3api get-bucket-location \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:

```
{
    "LocationConstraint": "us-west-2"
}
```
For more information, see [General purpose buckets overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingBucket.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetBucketLocation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-bucket-location.html) in *AWS CLI Command Reference*.

## get-bucket-logging

<a name="s3_GetBucketLogging_cli_topic"></a>

The following code example shows how to use get-bucket-logging.

AWS CLI
To retrieve the logging status for a bucket
The following get-bucket-logging example retrieves the logging status for the specified bucket.

```
aws s3api get-bucket-logging \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:

```
{
    "LoggingEnabled": {
        "TargetPrefix": "",
        "TargetBucket": "amzn-s3-demo-bucket-logs"
    }
}
```
For more information, see [Logging requests with server access logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetBucketLogging](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-bucket-logging.html) in *AWS CLI Command Reference*.

## get-bucket-metrics-configuration

<a name="s3_GetBucketMetricsConfiguration_cli_topic"></a>

The following code example shows how to use get-bucket-metrics-configuration.

AWS CLI
To retrieve the metrics configuration for a bucket with a specific ID
The following get-bucket-metrics-configuration example displays the metrics configuration for the specified bucket and ID.

```
aws s3api get-bucket-metrics-configuration \
    --bucket {{amzn-s3-demo-bucket}} \
    --id {{123}}
```
Output:

```
{
    "MetricsConfiguration": {
        "Filter": {
            "Prefix": "logs"
        },
        "Id": "123"
    }
}
```
For more information, see [CloudWatch metrics configurations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/metrics-configurations.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetBucketMetricsConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-bucket-metrics-configuration.html) in *AWS CLI Command Reference*.

## get-bucket-notification-configuration

<a name="s3_GetBucketNotificationConfiguration_cli_topic"></a>

The following code example shows how to use get-bucket-notification-configuration.

AWS CLI
To retrieve the notification configuration of a bucket
The following get-bucket-notification-configuration example retrieves the notification configuration for a bucket named amzn-s3-demo-bucket.

```
aws s3api get-bucket-notification-configuration \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:

```
{
    "TopicConfigurations": [
        {
            "Id": "YmQzMmEwM2EjZWVlI0NGItNzVtZjI1MC00ZjgyLWZDBiZWNl",
            "TopicArn": "arn:aws:sns:us-west-2:123456789012:my-notification-topic",
            "Events": [
                "s3:ObjectCreated:*"
            ]
        }
    ]
}
```
For more information, see [Amazon S3 Event Notifications](https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventNotifications.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetBucketNotificationConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-bucket-notification-configuration.html) in *AWS CLI Command Reference*.
