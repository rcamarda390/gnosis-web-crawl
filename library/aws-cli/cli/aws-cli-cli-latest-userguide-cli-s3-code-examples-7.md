---
title: "Amazon S3 examples using AWS CLI: delete-bucket-inventory-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: delete-bucket-inventory-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-8.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: delete-bucket-inventory-configuration.

## delete-bucket-inventory-configuration

<a name="s3_DeleteBucketInventoryConfiguration_cli_topic"></a>

The following code example shows how to use delete-bucket-inventory-configuration.

AWS CLI
To delete the inventory configuration of a bucket
The following delete-bucket-inventory-configuration example deletes the inventory configuration with ID 1 for the specified bucket.

```
aws s3api delete-bucket-inventory-configuration \
    --bucket {{amzn-s3-demo-bucket}} \
    --id {{1}}
```
This command produces no output.
For more information, see [Cataloging and analyzing your data with S3 Inventory](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory.html) in the *Amazon S3 User Guide*.
+  For API details, see [DeleteBucketInventoryConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/delete-bucket-inventory-configuration.html) in *AWS CLI Command Reference*.

## delete-bucket-lifecycle

<a name="s3_DeleteBucketLifecycle_cli_topic"></a>

The following code example shows how to use delete-bucket-lifecycle.

AWS CLI
To delete the lifecycle configuration of a bucket
The following delete-bucket-lifecycle example deletes a lifecycle configuration from a bucket named amzn-s3-demo-bucket.

```
aws s3api delete-bucket-lifecycle \
    --bucket {{amzn-s3-demo-bucket}}
```
This command produces no output.
For more information, see [Managing the lifecycle of objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html) in the *Amazon S3 User Guide*.
+  For API details, see [DeleteBucketLifecycle](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/delete-bucket-lifecycle.html) in *AWS CLI Command Reference*.

## delete-bucket-metrics-configuration

<a name="s3_DeleteBucketMetricsConfiguration_cli_topic"></a>

The following code example shows how to use delete-bucket-metrics-configuration.

AWS CLI
To delete a metrics configuration for a bucket
The following delete-bucket-metrics-configuration example removes the metrics configuration for the specified bucket and ID.

```
aws s3api delete-bucket-metrics-configuration \
    --bucket {{amzn-s3-demo-bucket}} \
    --id {{123}}
```
This command produces no output.
For more information, see [CloudWatch metrics configurations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/metrics-configurations.html) in the *Amazon S3 User Guide*.
+  For API details, see [DeleteBucketMetricsConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/delete-bucket-metrics-configuration.html) in *AWS CLI Command Reference*.

## delete-bucket-ownership-controls

<a name="s3_DeleteBucketOwnershipControls_cli_topic"></a>

The following code example shows how to use delete-bucket-ownership-controls.

AWS CLI
To remove the bucket ownership settings of a bucket
The following delete-bucket-ownership-controls example removes the bucket ownership settings of a bucket.

```
aws s3api delete-bucket-ownership-controls \
    --bucket {{amzn-s3-demo-bucket}}
```
This command produces no output.
For more information, see [Setting Object Ownership on an existing bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-ownership-existing-bucket.html) in the *Amazon S3 User Guide*.
+  For API details, see [DeleteBucketOwnershipControls](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/delete-bucket-ownership-controls.html) in *AWS CLI Command Reference*.
