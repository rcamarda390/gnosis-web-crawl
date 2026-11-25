---
title: "AWS IoT Greengrass V2 examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_greengrassv2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Greengrass V2 examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrassv2-code-examples-2.md
---

# AWS IoT Greengrass V2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_greengrassv2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Greengrass V2 examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with AWS IoT Greengrass V2.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## associate-service-role-to-account

<a name="greengrassv2_AssociateServiceRoleToAccount_cli_topic"></a>

The following code example shows how to use associate-service-role-to-account.

AWS CLI
To associate the Greengrass service role to your AWS account
The following associate-service-role-to-account example associates a service role with AWS IoT Greengrass for your AWS account.

```
aws greengrassv2 associate-service-role-to-account \
    --role-arn {{arn:aws:iam::123456789012:role/service-role/Greengrass_ServiceRole}}
```
Output:

```
{
    "associatedAt": "2022-01-19T19:21:53Z"
}
```
For more information, see [Greengrass service role](https://docs.aws.amazon.com/greengrass/v2/developerguide/greengrass-service-role.html) in the *AWS IoT Greengrass V2 Developer Guide*.
+  For API details, see [AssociateServiceRoleToAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrassv2/associate-service-role-to-account.html) in *AWS CLI Command Reference*.

## batch-associate-client-device-with-core-device

<a name="greengrassv2_BatchAssociateClientDeviceWithCoreDevice_cli_topic"></a>

The following code example shows how to use batch-associate-client-device-with-core-device.

AWS CLI
To associate client devices with a core device
The following batch-associate-client-device-with-core-device example associates two client devices with a core device.

```
aws greengrassv2 batch-associate-client-device-with-core-device \
    --core-device-thing-name {{MyGreengrassCore}} \
    --entries {{thingName=MyClientDevice1}} {{thingName=MyClientDevice2}}
```
Output:

```
{
    "errorEntries": []
}
```
For more information, see [Interact with local IoT devices](https://docs.aws.amazon.com/greengrass/v2/developerguide/interact-with-local-iot-devices.html) in the *AWS IoT Greengrass V2 Developer Guide*.
+  For API details, see [BatchAssociateClientDeviceWithCoreDevice](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrassv2/batch-associate-client-device-with-core-device.html) in *AWS CLI Command Reference*.

## batch-disassociate-client-device-from-core-device

<a name="greengrassv2_BatchDisassociateClientDeviceFromCoreDevice_cli_topic"></a>

The following code example shows how to use batch-disassociate-client-device-from-core-device.

AWS CLI
To disassociate client devices from a core device
The following batch-disassociate-client-device-from-core-device example disassociates two client devices from a core device.

```
aws greengrassv2 batch-disassociate-client-device-from-core-device \
    --core-device-thing-name {{MyGreengrassCore}} \
    --entries {{thingName=MyClientDevice1}} {{thingName=MyClientDevice2}}
```
Output:

```
{
    "errorEntries": []
}
```
For more information, see [Interact with local IoT devices](https://docs.aws.amazon.com/greengrass/v2/developerguide/interact-with-local-iot-devices.html) in the *AWS IoT Greengrass V2 Developer Guide*.
+  For API details, see [BatchDisassociateClientDeviceFromCoreDevice](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrassv2/batch-disassociate-client-device-from-core-device.html) in *AWS CLI Command Reference*.
