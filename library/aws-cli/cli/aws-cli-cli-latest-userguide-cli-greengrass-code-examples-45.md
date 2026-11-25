---
title: "AWS IoT Greengrass examples using AWS CLI: update-device-definition"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_greengrass_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Greengrass examples using AWS CLI: update-device-definition."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples-44.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples-46.md
---

# AWS IoT Greengrass examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_greengrass_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Greengrass examples using AWS CLI: update-device-definition.

## update-device-definition

<a name="greengrass_UpdateDeviceDefinition_cli_topic"></a>

The following code example shows how to use update-device-definition.

AWS CLI
To update a device definition
The following update-device-definition example changes the name of the specified device definition. You can only update the name property of a device definition.

```
aws greengrass update-device-definition \
    --device-definition-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --name {{"TemperatureSensors"}}
```
This command produces no output.
For more information, see [Overview of the AWS IoT Greengrass group object model](https://docs.aws.amazon.com/greengrass/v1/developerguide/deployments.html#api-overview) in the *AWS IoT Greengrass Version 1 Developer Guide*.
+  For API details, see [UpdateDeviceDefinition](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/update-device-definition.html) in *AWS CLI Command Reference*.

## update-function-definition

<a name="greengrass_UpdateFunctionDefinition_cli_topic"></a>

The following code example shows how to use update-function-definition.

AWS CLI
To update the name for a function definition
The following update-function-definition example updates the name for the specified function definition. If you want to update the details for the function, use the create-function-definition-version command to create a new version.

```
aws greengrass update-function-definition \
    --function-definition-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --name {{ObsoleteFunction}}
```
This command produces no output.
For more information, see [Run Lambda functions on the AWS IoT Greengrass core](https://docs.aws.amazon.com/greengrass/v1/developerguide/lambda-functions.html) in the *AWS IoT Greengrass Developer Guide*.
+  For API details, see [UpdateFunctionDefinition](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/update-function-definition.html) in *AWS CLI Command Reference*.

## update-group-certificate-configuration

<a name="greengrass_UpdateGroupCertificateConfiguration_cli_topic"></a>

The following code example shows how to use update-group-certificate-configuration.

AWS CLI
To update the expiry of a group's certificates
The following update-group-certificate-configuration example sets a 10-day expiry for the certificates generated for the specified group.

```
aws greengrass update-group-certificate-configuration \
    --group-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --certificate-expiry-in-milliseconds {{864000000}}
```
Output:

```
{
    "CertificateExpiryInMilliseconds": "864000000",
    "CertificateAuthorityExpiryInMilliseconds": "2524607999000",
    "GroupId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Overview of AWS IoT Greengrass security](https://docs.aws.amazon.com/greengrass/v1/developerguide/gg-sec.html) in the *AWS IoT Greengrass Developer Guide*.
+  For API details, see [UpdateGroupCertificateConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/update-group-certificate-configuration.html) in *AWS CLI Command Reference*.

## update-group

<a name="greengrass_UpdateGroup_cli_topic"></a>

The following code example shows how to use update-group.

AWS CLI
To update the group name
The following update-group example updates the name of the specified Greengrass group. If you want to update the details for the group, use the create-group-version command to create a new version.

```
aws greengrass update-group \
    --group-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --name {{TestGroup4of6}}
```
This command produces no output.
For more information, see [Provision an AWS IoT thing to use as a Greengrass core](https://docs.aws.amazon.com/greengrass/v1/developerguide/provision-core.html) in the *AWS IoT Greengrass Developer Guide*.
+  For API details, see [UpdateGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/update-group.html) in *AWS CLI Command Reference*.
