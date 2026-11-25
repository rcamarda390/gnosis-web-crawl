---
title: "Amazon S3 examples using AWS CLI: put-bucket-notification"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: put-bucket-notification."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-34.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-36.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: put-bucket-notification.

## put-bucket-notification

<a name="s3_PutBucketNotification_cli_topic"></a>

The following code example shows how to use put-bucket-notification.

AWS CLI
To apply a notification configuration to a bucket
The following put-bucket-notification example applies a notification configuration to a bucket named amzn-s3-demo-bucket.

```
aws s3api put-bucket-notification \
    --bucket {{amzn-s3-demo-bucket}} \
    --notification-configuration {{file://notification.json}}
```
This command produces no output.
The file notification.json is a JSON document in the current folder that specifies an SNS topic and an event type to monitor.
Contents of notification.json:

```
{
    "TopicConfiguration": {
        "Event": "s3:ObjectCreated:*",
        "Topic": "arn:aws:sns:us-west-2:123456789012:s3-notification-topic"
    }
}
```
The SNS topic must have an IAM policy attached to it that allows Amazon S3 to publish to it:

```
{
    "Version":"2012-10-17",
    "Id": "example-ID",
    "Statement": [
        {
            "Sid": "example-statement-ID",
            "Effect": "Allow",
            "Principal": {
                "Service": "s3.amazonaws.com"
            },
            "Action": [
                "SNS:Publish"
            ],
            "Resource": "arn:aws:sns:us-west-2:123456789012:amzn-s3-demo-bucket",
            "Condition": {
                "ArnLike": {
                    "aws:SourceArn": "arn:aws:s3:*:*:amzn-s3-demo-bucket"
                }
            }
        }
    ]
}
```
For more information, see [Amazon S3 Event Notifications](https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventNotifications.html) in the *Amazon S3 User Guide*.
+  For API details, see [PutBucketNotification](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-bucket-notification.html) in *AWS CLI Command Reference*.

## put-bucket-ownership-controls

<a name="s3_PutBucketOwnershipControls_cli_topic"></a>

The following code example shows how to use put-bucket-ownership-controls.

AWS CLI
To update the bucket ownership settings of a bucket
The following put-bucket-ownership-controls example updates the bucket ownership settings of a bucket.

```
aws s3api put-bucket-ownership-controls \
    --bucket {{amzn-s3-demo-bucket}} \
    --ownership-controls="Rules=[{ObjectOwnership=BucketOwnerEnforced}]"
```
This command produces no output.
For more information, see [Setting Object Ownership on an existing bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-ownership-existing-bucket.html) in the *Amazon S3 User Guide*.
+  For API details, see [PutBucketOwnershipControls](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-bucket-ownership-controls.html) in *AWS CLI Command Reference*.
