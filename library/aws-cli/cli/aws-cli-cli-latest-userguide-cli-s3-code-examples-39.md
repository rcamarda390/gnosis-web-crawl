---
title: "Amazon S3 examples using AWS CLI: put-object-acl"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: put-object-acl."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-38.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-40.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: put-object-acl.

## put-object-acl

<a name="s3_PutObjectAcl_cli_topic"></a>

The following code example shows how to use put-object-acl.

AWS CLI
To set the access control list for an object
The following put-object-acl example grants full control to two AWS users (*user1@example.com* and *user2@example.com*) and read permission to everyone.

```
aws s3api put-object-acl \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{file.txt}} \
    --grant-full-control {{emailaddress=user1@example.com,emailaddress=user2@example.com}} \
    --grant-read {{uri=http://acs.amazonaws.com/groups/global/AllUsers}}
```
This command produces no output.
For more information, see [Access control list (ACL) overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html) in the *Amazon S3 User Guide*.
+  For API details, see [PutObjectAcl](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-object-acl.html) in *AWS CLI Command Reference*.

## put-object-legal-hold

<a name="s3_PutObjectLegalHold_cli_topic"></a>

The following code example shows how to use put-object-legal-hold.

AWS CLI
To apply a Legal Hold to an object
The following put-object-legal-hold example sets a Legal Hold on the object doc1.rtf.

```
aws s3api put-object-legal-hold \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{doc1.rtf}} \
    --legal-hold {{Status=ON}}
```
This command produces no output.
For more information, see [Locking objects with Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) in the *Amazon S3 User Guide*.
+  For API details, see [PutObjectLegalHold](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-object-legal-hold.html) in *AWS CLI Command Reference*.

## put-object-lock-configuration

<a name="s3_PutObjectLockConfiguration_cli_topic"></a>

The following code example shows how to use put-object-lock-configuration.

AWS CLI
To set an object lock configuration on a bucket
The following put-object-lock-configuration example sets a 50-day object lock on the specified bucket.

```
aws s3api put-object-lock-configuration \
    --bucket {{amzn-s3-demo-bucket}} \
    --object-lock-configuration '{{{ "ObjectLockEnabled": "Enabled", "Rule": { "DefaultRetention": { "Mode": "COMPLIANCE", "Days": 50 }}}}}'
```
This command produces no output.
For more information, see [Locking objects with Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) in the *Amazon S3 User Guide*.
+  For API details, see [PutObjectLockConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-object-lock-configuration.html) in *AWS CLI Command Reference*.

## put-object-retention

<a name="s3_PutObjectRetention_cli_topic"></a>

The following code example shows how to use put-object-retention.

AWS CLI
To set an object retention configuration for an object
The following put-object-retention example sets an object retention configuration for the specified object until 2025-01-01.

```
aws s3api put-object-retention \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{doc1.rtf}} \
    --retention '{{{ "Mode": "GOVERNANCE", "RetainUntilDate": "2025-01-01T00:00:00" }}}'
```
This command produces no output.
For more information, see [Locking objects with Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) in the *Amazon S3 User Guide*.
+  For API details, see [PutObjectRetention](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-object-retention.html) in *AWS CLI Command Reference*.
