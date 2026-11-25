---
title: "Amazon Cognito Identity Provider examples using AWS CLI: get-device"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Cognito Identity Provider examples using AWS CLI: get-device."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-27.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-29.md
---

# Amazon Cognito Identity Provider examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Cognito Identity Provider examples using AWS CLI: get-device.

## get-device

<a name="cognito-identity-provider_GetDevice_cli_topic"></a>

The following code example shows how to use get-device.

AWS CLI
To get a device
The following get-device example displays one device for currently signed-in user.

```
aws cognito-idp get-device \
    --access-token {{eyJra456defEXAMPLE}} \
    --device-key {{us-west-2_a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "Device": {
        "DeviceKey": "us-west-2_a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "DeviceAttributes": [
            {
                "Name": "device_status",
                "Value": "valid"
            },
            {
                "Name": "device_name",
                "Value": "MyDevice"
            },
            {
                "Name": "dev:device_arn",
                "Value": "arn:aws:cognito-idp:us-west-2:123456789012:owner/diego.us-west-2_EXAMPLE/device/us-west-2_a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            },
            {
                "Name": "dev:device_owner",
                "Value": "diego.us-west-2_EXAMPLE"
            },
            {
                "Name": "last_ip_used",
                "Value": "192.0.2.1"
            },
            {
                "Name": "dev:device_remembered_status",
                "Value": "remembered"
            },
            {
                "Name": "dev:device_sdk",
                "Value": "aws-sdk"
            }
        ],
        "DeviceCreateDate": 1715100742.022,
        "DeviceLastModifiedDate": 1723233651.167,
        "DeviceLastAuthenticatedDate": 1715100742.0
    }
}
```
For more information, see [Working with user devices in your user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [GetDevice](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/get-device.html) in *AWS CLI Command Reference*.

## get-group

<a name="cognito-identity-provider_GetGroup_cli_topic"></a>

The following code example shows how to use get-group.

AWS CLI
To get information about a group
The following get-group example lists the properties of the user group named MyGroup. This group has a precedence and an IAM role associated with it.

```
aws cognito-idp get-group \
    --user-pool-id {{us-west-2_EXAMPLE}} \
    --group-name {{MyGroup}}
```
Output:

```
{
    "Group": {
        "GroupName": "MyGroup",
        "UserPoolId": "us-west-2_EXAMPLE",
        "RoleArn": "arn:aws:iam::123456789012:role/example-cognito-role",
        "Precedence": 7,
        "LastModifiedDate": 1697211218.305,
        "CreationDate": 1611685503.954
    }
}
```
For more information, see [Adding groups to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-user-groups.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [GetGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/get-group.html) in *AWS CLI Command Reference*.
