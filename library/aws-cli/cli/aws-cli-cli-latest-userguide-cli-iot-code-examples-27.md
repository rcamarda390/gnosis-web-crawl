---
title: "AWS IoT examples using AWS CLI: describe-authorizer"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: describe-authorizer."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-26.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-28.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: describe-authorizer.

## describe-authorizer

<a name="iot_DescribeAuthorizer_cli_topic"></a>

The following code example shows how to use describe-authorizer.

AWS CLI
To get information about a custom authorizer
The following describe-authorizer example displays details for the specified custom authorizer.

```
aws iot describe-authorizer \
    --authorizer-name {{CustomAuthorizer}}
```
Output:

```
{
    "authorizerDescription": {
        "authorizerName": "CustomAuthorizer",
        "authorizerArn": "arn:aws:iot:us-west-2:123456789012:authorizer/CustomAuthorizer",
        "authorizerFunctionArn": "arn:aws:lambda:us-west-2:123456789012:function:CustomAuthorizerFunction",
        "tokenKeyName": "MyAuthToken",
        "tokenSigningPublicKeys": {
            "FIRST_KEY": "-----BEGIN PUBLIC KEY-----\nMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEA1uJOB4lQPgG/lM6ZfIwo\nZ+7ENxAio9q6QD4FFqjGZsvjtYwjoe1RKK0U8Eq9xb5O3kRSmyIwTzwzm/f4Gf0Y\nZUloJ+t3PUUwHrmbYTAgTrCUgRFygjfgVwGCPs5ZAX4Eyqt5cr+AIHIiUDbxSa7p\nzwOBKPeic0asNJpqT8PkBbRaKyleJh5oo81NDHHmVtbBm5A5YiJjqYXLaVAowKzZ\n+GqsNvAQ9Jy1wI2VrEa1OfL8flDB/BJLm7zjpfPOHDJQgID0XnZwAlNnZcOhCwIx\n50g2LW2Oy9R/dmqtDmJiVP97Z4GykxPvwlYHrUXY0iW1R3AR/Ac1NhCTGZMwVDB1\nlQIDAQAB\n-----END PUBLIC KEY-----"
        },
        "status": "ACTIVE",
        "creationDate": 1571245658.069,
        "lastModifiedDate": 1571245658.069
    }
}
```
For more information, see [Creating and managing custom authorizers (CLI)](https://docs.aws.amazon.com/iot/latest/developerguide/config-custom-auth.html) in the *AWS IoT Developer Guide*.
+  For API details, see [DescribeAuthorizer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/describe-authorizer.html) in *AWS CLI Command Reference*.

## describe-billing-group

<a name="iot_DescribeBillingGroup_cli_topic"></a>

The following code example shows how to use describe-billing-group.

AWS CLI
To get information about a billing group
The following describe-billing-group example gets information for the specified billing group.

```
aws iot describe-billing-group \
    --billing-group-name {{GroupOne}}
```
Output:

```
{
    "billingGroupName": "GroupOne",
    "billingGroupId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "billingGroupArn": "arn:aws:iot:us-west-2:123456789012:billinggroup/GroupOne",
    "version": 1,
    "billingGroupProperties": {},
    "billingGroupMetadata": {
        "creationDate": 1560199355.378
    }
}
```
For more information, see [Billing Groups](https://docs.aws.amazon.com/iot/latest/developerguide/tagging-iot-billing-groups.html) in the *AWS IoT Developers Guide*.
+  For API details, see [DescribeBillingGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/describe-billing-group.html) in *AWS CLI Command Reference*.

## describe-ca-certificate

<a name="iot_DescribeCaCertificate_cli_topic"></a>

The following code example shows how to use describe-ca-certificate.

AWS CLI
To get details about a CA certificate
The following describe-ca-certificate example displays the details for the specified CA certificate.

```
aws iot describe-ca-certificate \
    --certificate-id {{f4efed62c0142f16af278166f61962501165c4f0536295207426460058cd1467}}
```
Output:
