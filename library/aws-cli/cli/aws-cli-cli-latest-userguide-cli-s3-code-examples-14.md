---
title: "Amazon S3 examples using AWS CLI: get-bucket-notification"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: get-bucket-notification."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-15.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: get-bucket-notification.

## get-bucket-notification

<a name="s3_GetBucketNotification_cli_topic"></a>

The following code example shows how to use get-bucket-notification.

AWS CLI
To retrieve the notification configuration of a bucket
The following get-bucket-notification example retrieves the notification configuration for a bucket named amzn-s3-demo-bucket.

```
aws s3api get-bucket-notification \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:

```
{
    "TopicConfiguration": {
        "Topic": "arn:aws:sns:us-west-2:123456789012:my-notification-topic",
        "Id": "YmQzMmEwM2EjZWVlI0NGItNzVtZjI1MC00ZjgyLWZDBiZWNl",
        "Event": "s3:ObjectCreated:*",
        "Events": [
            "s3:ObjectCreated:*"
        ]
    }
}
```
For more information, see [Amazon S3 Event Notifications](https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventNotifications.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetBucketNotification](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-bucket-notification.html) in *AWS CLI Command Reference*.

## get-bucket-ownership-controls

<a name="s3_GetBucketOwnershipControls_cli_topic"></a>

The following code example shows how to use get-bucket-ownership-controls.

AWS CLI
To retrieve the bucket ownership settings of a bucket
The following get-bucket-ownership-controls example retrieves the bucket ownership settings of a bucket.

```
aws s3api get-bucket-ownership-controls \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:

```
{
    "OwnershipControls": {
        "Rules": [
            {
                "ObjectOwnership": "BucketOwnerEnforced"
            }
        ]
    }
}
```
For more information, see [Viewing the Object Ownership setting for an S3 bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-ownership-retrieving.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetBucketOwnershipControls](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-bucket-ownership-controls.html) in *AWS CLI Command Reference*.

## get-bucket-policy-status

<a name="s3_GetBucketPolicyStatus_cli_topic"></a>

The following code example shows how to use get-bucket-policy-status.

AWS CLI
To retrieve the policy status for a bucket indicating whether the bucket is public
The following get-bucket-policy-status example retrieves the policy status for the bucket amzn-s3-demo-bucket.

```
aws s3api get-bucket-policy-status \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:

```
{
    "PolicyStatus": {
        "IsPublic": false
    }
}
```
For more information, see [Blocking public access to your Amazon S3 storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetBucketPolicyStatus](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-bucket-policy-status.html) in *AWS CLI Command Reference*.
