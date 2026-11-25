---
title: "AWS IoT examples using AWS CLI: test-invoke-authorizer"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: test-invoke-authorizer."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-69.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-71.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: test-invoke-authorizer.

## test-invoke-authorizer

<a name="iot_TestInvokeAuthorizer_cli_topic"></a>

The following code example shows how to use test-invoke-authorizer.

AWS CLI
To test your custom authorizer
The following test-invoke-authorizer example testS your custom authorizer.

```
aws iot test-invoke-authorizer \
    --authorizer-name {{IoTAuthorizer}} \
    --token {{allow}} \
    --token-signature {{"mE0GvaHqy9nER/FdgtJX5lXYEJ3b3vE7t1gEszc0TKGgLKWXTnPkb2AbKnOAZ8lGyoN5dVtWDWVmr25m7++zjbYIMk2TBvyGXhOmvKFBPkdgyA43KL6SiZy0cTqlPMcQDsP7VX2rXr7CTowCxSNKphGXdQe0/I5dQ+JO6KUaHwCmupt0/MejKtaNwiia064j6wprOAUwG5S1IYFuRd0X+wfo8pb0DubAIX1Ua705kuhRUcTx4SxUShEYKmN4IDEvLB6FsIr0B2wvB7y4iPmcajxzGl02ExvyCUNctCV9dYlRRGJj0nsGzBIXOI4sGytPfqlA7obdgmN22pkDzYvwjQ=="}}
```
Output:

```
{
    "isAuthenticated": true,
    "principalId": "principalId",
    "policyDocuments": [
        "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Action\":\"iot:Publish\",\"Effect\":\"Allow\",\"Resource\":\"arn:aws:iot:us-west-2:123456789012:topic/customauthtesting\"}]}"
    ],
    "refreshAfterInSeconds": 600,
    "disconnectAfterInSeconds": 3600
}
```
For more information, see [Creating and managing custom authorizers (CLI)](https://docs.aws.amazon.com/iot/latest/developerguide/config-custom-auth.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [TestInvokeAuthorizer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/test-invoke-authorizer.html) in *AWS CLI Command Reference*.

## transfer-certificate

<a name="iot_TransferCertificate_cli_topic"></a>

The following code example shows how to use transfer-certificate.

AWS CLI
To transfer a device certificate to a different AWS account
The following transfer-certificate example transfers a device certificate to another AWS account. The certificate and AWS account are identified by ID.

```
aws iot transfer-certificate \
    --certificate-id {{488b6a7f2acdeb00a77384e63c4e40b18b1b3caaae57b7272ba44c45e3448142}} \
    --target-aws-account {{123456789111}}
```
Output:

```
{
    "transferredCertificateArn": "arn:aws:iot:us-west-2:123456789111:cert/488b6a7f2acdeb00a77384e63c4e40b18b1b3caaae57b7272ba44c45e3448142"
}
```
For more information, see [Transfer a certificate to another account](https://docs.aws.amazon.com/iot/latest/developerguide/transfer-cert.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [TransferCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/transfer-certificate.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="iot_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove a tag key from a resource
The following untag-resource example removes the tag MyTag and its value from the thing group LightBulbs.

```
aws iot untag-resource \
    --resource-arn {{"arn:aws:iot:us-west-2:123456789012:thinggroup/LightBulbs"}} \
    --tag-keys {{MyTag}}
```
This command produces no output.
For more information, see [Tagging Your AWS IoT Resources](https://docs.aws.amazon.com/iot/latest/developerguide/tagging-iot.html) in the *AWS IoT Developer Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/untag-resource.html) in *AWS CLI Command Reference*.
