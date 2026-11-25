---
title: "Security Lake examples using AWS CLI: create-data-lake (cont. 3)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_securitylake_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Security Lake examples using AWS CLI: create-data-lake (cont. 3)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securitylake-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securitylake-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securitylake-code-examples-5.md
---

# Security Lake examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_securitylake_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Lake examples using AWS CLI: create-data-lake (cont. 3).

## create-data-lake (cont. 3)

```
{
    "dataLakes": [
        {
            "createStatus": "COMPLETED",
            "dataLakeArn": "arn:aws:securitylake:us-east-2:123456789012:data-lake/default",
            "encryptionConfiguration": {
                "kmsKeyId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
            },
            "lifecycleConfiguration": {
                "expiration": {
                    "days": 500
                },
                "transitions": [
                    {
                        "days": 30,
                        "storageClass": "GLACIER"
                    }
                ]
            },
            "region": "us-east-2",
            "replicationConfiguration": {
                "regions": [
                    "ap-northeast-3"
                ],
                "roleArn": "arn:aws:securitylake:ap-northeast-3:123456789012:data-lake/default"
            },
            "s3BucketArn": "arn:aws:s3:::aws-security-data-lake-us-east-2-cehuifzl5rwmhm6m62h7zhvtseogr9",
            "updateStatus": {
                "exception": {},
                "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
                "status": "INITIALIZED"
            }
        }
    ]
}
```
For more information, see [Getting started with Amazon Security Lake](https://docs.aws.amazon.com/security-lake/latest/userguide/getting-started.html) in the *Amazon Security Lake User Guide*.
+  For API details, see [CreateDataLake](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securitylake/create-data-lake.html) in *AWS CLI Command Reference*.

## create-subscriber-notification

<a name="securitylake_CreateSubscriberNotification_cli_topic"></a>

The following code example shows how to use create-subscriber-notification.

AWS CLI
To create a subscriber notification
The following create-subscriber-notification example shows how to specify subscriber notification to create a notification when new data is written to the data lake.

```
aws securitylake create-subscriber-notification \
    --subscriber-id {{"12345ab8-1a34-1c34-1bd4-12345ab9012"}} \
    --configuration '{{{"httpsNotificationConfiguration": {"targetRoleArn":"arn:aws:iam::XXX:role/service-role/RoleName", "endpoint":"https://account-management.$3.$2.securitylake.aws.dev/v1/datalake"}}}}'
```
Output:

```
{
    "subscriberEndpoint": "https://account-management.$3.$2.securitylake.aws.dev/v1/datalake"
}
```
For more information, see [Subscriber management](https://docs.aws.amazon.com/security-lake/latest/userguide/subscriber-management.html) in the *Amazon Security Lake User Guide*.
+  For API details, see [CreateSubscriberNotification](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securitylake/create-subscriber-notification.html) in *AWS CLI Command Reference*.

## create-subscriber

<a name="securitylake_CreateSubscriber_cli_topic"></a>

The following code example shows how to use create-subscriber.

AWS CLI
Example 1: To create a subscriber with data access
The following create-subscriber example creates a subscriber in Security Lake with access to data in the current AWS Region for the specified subscriber identity for an AWS source.

```
aws securitylake create-subscriber \
    --access-types {{"S3"}} \
    --sources '{{[{"awsLogSource": {"sourceName": "VPC_FLOW","sourceVersion": "2.0"}}]}}' \
    --subscriber-name '{{opensearch-s3}}' \
    --subscriber-identity '{{{"principal": "123456789111","externalId": "123456789012"}}}'
```
Output:
