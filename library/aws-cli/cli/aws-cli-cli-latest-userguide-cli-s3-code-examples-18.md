---
title: "Amazon S3 examples using AWS CLI: get-object-lock-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: get-object-lock-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-17.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-19.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: get-object-lock-configuration.

## get-object-lock-configuration

<a name="s3_GetObjectLockConfiguration_cli_topic"></a>

The following code example shows how to use get-object-lock-configuration.

AWS CLI
To retrieve an object lock configuration for a bucket
The following get-object-lock-configuration example retrieves the object lock configuration for the specified bucket.

```
aws s3api get-object-lock-configuration \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:

```
{
    "ObjectLockConfiguration": {
        "ObjectLockEnabled": "Enabled",
        "Rule": {
            "DefaultRetention": {
                "Mode": "COMPLIANCE",
                "Days": 50
            }
        }
    }
}
```
For more information, see [Configuring S3 Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock-configure.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetObjectLockConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-object-lock-configuration.html) in *AWS CLI Command Reference*.

## get-object-retention

<a name="s3_GetObjectRetention_cli_topic"></a>

The following code example shows how to use get-object-retention.

AWS CLI
To retrieve the object retention configuration for an object
The following get-object-retention example retrieves the object retention configuration for the specified object.

```
aws s3api get-object-retention \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{doc1.rtf}}
```
Output:

```
{
    "Retention": {
        "Mode": "GOVERNANCE",
        "RetainUntilDate": "2025-01-01T00:00:00.000Z"
    }
}
```
For more information, see [Locking objects with Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetObjectRetention](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-object-retention.html) in *AWS CLI Command Reference*.

## get-object-tagging

<a name="s3_GetObjectTagging_cli_topic"></a>

The following code example shows how to use get-object-tagging.

AWS CLI
To retrieve the tags attached to an object
The following get-object-tagging example retrieves the values for the specified key from the specified object.

```
aws s3api get-object-tagging \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{doc1.rtf}}
```
Output:

```
{
    "TagSet": [
        {
            "Value": "confidential",
            "Key": "designation"
        }
    ]
}
```
The following get-object-tagging example tries to retrieve the tag sets of the object doc2.rtf, which has no tags.

```
aws s3api get-object-tagging \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{doc2.rtf}}
```
Output:

```
{
    "TagSet": []
}
```
The following get-object-tagging example retrieves the tag sets of the object doc3.rtf, which has multiple tags.

```
aws s3api get-object-tagging \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{doc3.rtf}}
```
Output:

```
{
    "TagSet": [
        {
            "Value": "confidential",
            "Key": "designation"
        },
        {
            "Value": "finance",
            "Key": "department"
        },
        {
            "Value": "payroll",
            "Key": "team"
        }
    ]
}
```
For more information, see [Tagging your objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-tagging.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetObjectTagging](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-object-tagging.html) in *AWS CLI Command Reference*.
