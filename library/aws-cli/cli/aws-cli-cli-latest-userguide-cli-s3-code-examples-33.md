---
title: "Amazon S3 examples using AWS CLI: put-bucket-logging"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: put-bucket-logging."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-32.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-34.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: put-bucket-logging.

## put-bucket-logging

<a name="s3_PutBucketLogging_cli_topic"></a>

The following code example shows how to use put-bucket-logging.

AWS CLI
Example 1: To set bucket policy logging
The following put-bucket-logging example sets the logging policy for *amzn-s3-demo-bucket*. First, grant the logging service principal permission in your bucket policy using the put-bucket-policy command.

```
aws s3api put-bucket-policy \
    --bucket {{amzn-s3-demo-bucket}} \
    --policy {{file://policy.json}}
```
Contents of policy.json:

```
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "S3ServerAccessLogsPolicy",
            "Effect": "Allow",
            "Principal": {"Service": "logging.s3.amazonaws.com"},
            "Action": "s3:PutObject",
            "Resource": "arn:aws:s3:::amzn-s3-demo-bucket/Logs/*",
            "Condition": {
                "ArnLike": {"aws:SourceARN": "arn:aws:s3:::SOURCE-BUCKET-NAME"},
                "StringEquals": {"aws:SourceAccount": "SOURCE-AWS-ACCOUNT-ID"}
            }
        }
    ]
}
```
To apply the logging policy, use put-bucket-logging.

```
aws s3api put-bucket-logging \
    --bucket {{amzn-s3-demo-bucket}} \
    --bucket-logging-status {{file://logging.json}}
```
Contents of logging.json:

```
{
    "LoggingEnabled": {
        "TargetBucket": "amzn-s3-demo-bucket",
        "TargetPrefix": "Logs/"
    }
}
```
This command produces no output.
The put-bucket-policy command is required to grant s3:PutObject permissions to the logging service principal.
For more information, see [Amazon S3 Server Access Logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html) in the *Amazon S3 User Guide*.
Example 2: To set a bucket policy for logging access to only a single user
The following put-bucket-logging example sets the logging policy for *amzn-s3-demo-bucket*. The AWS user *bob@example.com* will have full control over the log files, and no one else has any access. First, grant S3 permission with put-bucket-acl.

## put-bucket-logging (cont. 1)

```
aws s3api put-bucket-acl \
    --bucket {{amzn-s3-demo-bucket}} \
    --grant-write {{URI=http://acs.amazonaws.com/groups/s3/LogDelivery}} \
    --grant-read-acp {{URI=http://acs.amazonaws.com/groups/s3/LogDelivery}}
```
Then apply the logging policy using put-bucket-logging.

```
aws s3api put-bucket-logging \
    --bucket {{amzn-s3-demo-bucket}} \
    --bucket-logging-status {{file://logging.json}}
```
Contents of logging.json:

```
{
    "LoggingEnabled": {
        "TargetBucket": "amzn-s3-demo-bucket",
        "TargetPrefix": "amzn-s3-demo-bucket-logs/",
        "TargetGrants": [
            {
                "Grantee": {
                    "Type": "AmazonCustomerByEmail",
                    "EmailAddress": "bob@example.com"
                },
                "Permission": "FULL_CONTROL"
            }
        ]
    }
}
```
This command produces no output.
the put-bucket-acl command is required to grant S3's log delivery system the necessary permissions (write and read-acp permissions).
For more information, see [Amazon S3 Server Access Logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html) in the *Amazon S3 Developer Guide*.
+  For API details, see [PutBucketLogging](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-bucket-logging.html) in *AWS CLI Command Reference*.
