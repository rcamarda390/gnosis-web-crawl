---
title: "AWS IoT examples using AWS CLI: search-index"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: search-index."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-66.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-68.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: search-index.

## search-index

<a name="iot_SearchIndex_cli_topic"></a>

The following code example shows how to use search-index.

AWS CLI
To query the thing index
The following search-index example queries the AWS_Things index for things that have a type of LightBulb.

```
aws iot search-index \
    --index-name {{"AWS_Things"}} \
    --query-string {{"thingTypeName:LightBulb"}}
```
Output:

```
{
    "things": [
        {
            "thingName": "MyLightBulb",
            "thingId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "thingTypeName": "LightBulb",
            "thingGroupNames": [
                "LightBulbs",
                "DeadBulbs"
            ],
            "attributes": {
                "model": "123",
                "wattage": "75"
            },
            "connectivity": {
                "connected": false
            }
        },
        {
            "thingName": "ThirdBulb",
            "thingId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "thingTypeName": "LightBulb",
            "attributes": {
                "model": "123",
                "wattage": "75"
            },
            "connectivity": {
                "connected": false
            }
        },
        {
            "thingName": "MyOtherLightBulb",
            "thingId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "thingTypeName": "LightBulb",
            "attributes": {
                "model": "123",
                "wattage": "75"
            },
            "connectivity": {
                "connected": false
            }
        }
    ]
}
```
For more information, see [Managing Thing Indexing](https://docs.aws.amazon.com/iot/latest/developerguide/managing-index.html) in the *AWS IoT Developer Guide*.
+  For API details, see [SearchIndex](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/search-index.html) in *AWS CLI Command Reference*.

## set-default-authorizer

<a name="iot_SetDefaultAuthorizer_cli_topic"></a>

The following code example shows how to use set-default-authorizer.

AWS CLI
To set a default authorizer
The following set-default-authorizer example sets the custom authorizer named CustomAuthorizer as the default authorizer.

```
aws iot set-default-authorizer \
    --authorizer-name {{CustomAuthorizer}}
```
Output:

```
{
    "authorizerName": "CustomAuthorizer",
    "authorizerArn": "arn:aws:iot:us-west-2:123456789012:authorizer/CustomAuthorizer"
}
```
For more information, see [Creating and managing custom authorizers (CLI)](https://docs.aws.amazon.com/iot/latest/developerguide/config-custom-auth.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [SetDefaultAuthorizer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/set-default-authorizer.html) in *AWS CLI Command Reference*.

## set-default-policy-version

<a name="iot_SetDefaultPolicyVersion_cli_topic"></a>

The following code example shows how to use set-default-policy-version.

AWS CLI
To set the default version for a policy
The following set-default-policy-version example sets the default version to 2 for the policy named UpdateDeviceCertPolicy.

```
aws iot set-default-policy-version \
    --policy-name {{UpdateDeviceCertPolicy}} \
    --policy-version-id {{2}}
```
This command produces no output.
For more information, see [AWS IoT Core policies](https://docs.aws.amazon.com/iot/latest/developerguide/iot-policies.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [SetDefaultPolicyVersion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/set-default-policy-version.html) in *AWS CLI Command Reference*.
