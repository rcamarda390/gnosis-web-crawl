---
title: "Amazon S3 examples using AWS CLI: put-bucket-inventory-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: put-bucket-inventory-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-30.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-32.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: put-bucket-inventory-configuration.

## put-bucket-inventory-configuration

<a name="s3_PutBucketInventoryConfiguration_cli_topic"></a>

The following code example shows how to use put-bucket-inventory-configuration.

AWS CLI
Example 1: To set an inventory configuration for a bucket
The following put-bucket-inventory-configuration example sets a weekly ORC-formatted inventory report for the bucket amzn-s3-demo-bucket.

```
aws s3api put-bucket-inventory-configuration \
    --bucket {{amzn-s3-demo-bucket}} \
    --id {{1}} \
    --inventory-configuration '{{{"Destination": { "S3BucketDestination": { "AccountId": "123456789012", "Bucket": "arn:aws:s3:::amzn-s3-demo-bucket", "Format": "ORC" }}, "IsEnabled": true, "Id": "1", "IncludedObjectVersions": "Current", "Schedule": { "Frequency": "Weekly" }}}}'
```
This command produces no output.
For more information, see [Cataloging and analyzing your data with S3 Inventory](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory.html) in the *Amazon S3 User Guide*.
Example 2: To set an inventory configuration for a bucket
The following put-bucket-inventory-configuration example sets a daily CSV-formatted inventory report for the bucket amzn-s3-demo-bucket.

```
aws s3api put-bucket-inventory-configuration \
    --bucket {{amzn-s3-demo-bucket}} \
    --id {{2}} \
    --inventory-configuration '{{{"Destination": { "S3BucketDestination": { "AccountId": "123456789012", "Bucket": "arn:aws:s3:::amzn-s3-demo-bucket", "Format": "CSV" }}, "IsEnabled": true, "Id": "2", "IncludedObjectVersions": "Current", "Schedule": { "Frequency": "Daily" }}}}'
```
This command produces no output.
For more information, see [Cataloging and analyzing your data with S3 Inventory](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory.html) in the *Amazon S3 User Guide*.
+  For API details, see [PutBucketInventoryConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-bucket-inventory-configuration.html) in *AWS CLI Command Reference*.

## put-bucket-lifecycle-configuration

<a name="s3_PutBucketLifecycleConfiguration_cli_topic"></a>

The following code example shows how to use put-bucket-lifecycle-configuration.

AWS CLI
To apply a lifecycle configuration to a bucket
The following put-bucket-lifecycle-configuration example applies a lifecycle configuration to a bucket named amzn-s3-demo-bucket.

```
aws s3api put-bucket-lifecycle-configuration \
    --bucket {{amzn-s3-demo-bucket}} \
    --lifecycle-configuration {{file://lifecycle.json}}
```
The file lifecycle.json is a JSON document in the current folder that specifies two rules.
Contents of lifecycle.json:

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
                    "NoncurrentDays": 2,
                    "StorageClass": "GLACIER"
                }
            ],
            "ID": "Move old versions to Glacier"
        }
    ]
}
```
Output:
