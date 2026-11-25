---
title: "Security Lake examples using AWS CLI: update-data-lake (cont. 3)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_securitylake_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Security Lake examples using AWS CLI: update-data-lake (cont. 3)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securitylake-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securitylake-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securitylake-code-examples-16.md
---

# Security Lake examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_securitylake_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Lake examples using AWS CLI: update-data-lake (cont. 3).

## update-data-lake (cont. 3)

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
+  For API details, see [UpdateDataLake](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securitylake/update-data-lake.html) in *AWS CLI Command Reference*.

## update-subscriber-notification

<a name="securitylake_UpdateSubscriberNotification_cli_topic"></a>

The following code example shows how to use update-subscriber-notification.

AWS CLI
To update a subscriber notification
The following update-subscriber-notification example shows how you can update the notification method for a subscriber.

```
aws securitylake update-subscriber-notification \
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
+  For API details, see [UpdateSubscriberNotification](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securitylake/update-subscriber-notification.html) in *AWS CLI Command Reference*.

## update-subscriber

<a name="securitylake_UpdateSubscriber_cli_topic"></a>

The following code example shows how to use update-subscriber.

AWS CLI
To update an Amazon Security Lake subscriber.
The following update-subscriber example updates the security lake data access sources for a specific Security Lake subscriber.

```
aws securitylake update-subscriber \
    --subscriber-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:
