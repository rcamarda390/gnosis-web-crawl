---
title: "Amazon S3 examples using AWS CLI: get-bucket-inventory-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: get-bucket-inventory-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-13.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: get-bucket-inventory-configuration.

## get-bucket-inventory-configuration

<a name="s3_GetBucketInventoryConfiguration_cli_topic"></a>

The following code example shows how to use get-bucket-inventory-configuration.

AWS CLI
To retrieve the inventory configuration for a bucket
The following get-bucket-inventory-configuration example retrieves the inventory configuration for the specified bucket with ID 1.

```
aws s3api get-bucket-inventory-configuration \
    --bucket {{amzn-s3-demo-bucket}} \
    --id {{1}}
```
Output:

```
{
    "InventoryConfiguration": {
        "IsEnabled": true,
        "Destination": {
            "S3BucketDestination": {
                "Format": "ORC",
                "Bucket": "arn:aws:s3:::amzn-s3-demo-bucket",
                "AccountId": "123456789012"
            }
        },
        "IncludedObjectVersions": "Current",
        "Id": "1",
        "Schedule": {
            "Frequency": "Weekly"
        }
    }
}
```
For more information, see [Cataloging and analyzing your data with S3 Inventory](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetBucketInventoryConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-bucket-inventory-configuration.html) in *AWS CLI Command Reference*.

## get-bucket-lifecycle-configuration

<a name="s3_GetBucketLifecycleConfiguration_cli_topic"></a>

The following code example shows how to use get-bucket-lifecycle-configuration.

AWS CLI
To retrieve the lifecycle configuration of a bucket
The following get-bucket-lifecycle-configuration example retrieves the lifecycle configuration for a bucket named amzn-s3-demo-bucket.

```
aws s3api get-bucket-lifecycle-configuration \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:

```
{
    "Rules": [
        {
            "ID": "Move rotated logs to Glacier",
            "Prefix": "rotated/",
            "Status": "Enabled",
            "Transitions": [
                {
                    "Date": "2015-11-10T00:00:00.000Z",
                    "StorageClass": "GLACIER"
                }
            ]
        },
        {
            "Status": "Enabled",
            "Prefix": "",
            "NoncurrentVersionTransitions": [
                {
                    "NoncurrentDays": 0,
                    "StorageClass": "GLACIER"
                }
            ],
            "ID": "Move old versions to Glacier"
        }
    ]
}
```
For more information, see [Managing the lifecycle of objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetBucketLifecycleConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-bucket-lifecycle-configuration.html) in *AWS CLI Command Reference*.

## get-bucket-lifecycle

<a name="s3_GetBucketLifecycle_cli_topic"></a>

The following code example shows how to use get-bucket-lifecycle.

AWS CLI
To retrieve the lifecycle configuration of a bucket
The following get-bucket-lifecycle example retrieves the lifecycle configuration for a bucket named amzn-s3-demo-bucket.

```
aws s3api get-bucket-lifecycle \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:

```
{
    "Rules": [
        {
            "ID": "Move to Glacier after sixty days (objects in logs/2015/)",
            "Prefix": "logs/2015/",
            "Status": "Enabled",
            "Transition": {
                "Days": 60,
                "StorageClass": "GLACIER"
            }
        },
        {
            "Expiration": {
                "Date": "2016-01-01T00:00:00.000Z"
            },
            "ID": "Delete 2014 logs in 2016.",
            "Prefix": "logs/2014/",
            "Status": "Enabled"
        }
    ]
}
```
For more information, see [Managing the lifecycle of objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetBucketLifecycle](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-bucket-lifecycle.html) in *AWS CLI Command Reference*.
