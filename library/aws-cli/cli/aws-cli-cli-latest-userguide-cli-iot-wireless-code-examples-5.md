---
title: "AWS IoT Wireless examples using AWS CLI: delete-service-profile"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot-wireless_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Wireless examples using AWS CLI: delete-service-profile."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples-6.md
---

# AWS IoT Wireless examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot-wireless_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Wireless examples using AWS CLI: delete-service-profile.

## delete-service-profile

<a name="iot-wireless_DeleteServiceProfile_cli_topic"></a>

The following code example shows how to use delete-service-profile.

AWS CLI
To delete a service profile
The following delete-service-profile example deletes a service profile with the specified ID that you created.

```
aws iotwireless delete-service-profile \
    --id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Add profiles to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan-define-profiles.html) in the *AWS IoT Developers Guide*.
+  For API details, see [DeleteServiceProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/delete-service-profile.html) in *AWS CLI Command Reference*.

## delete-wireless-device

<a name="iot-wireless_DeleteWirelessDevice_cli_topic"></a>

The following code example shows how to use delete-wireless-device.

AWS CLI
To delete a wireless device
The following delete-wireless-device example deletes a wireless device that has the specified ID.

```
aws iotwireless delete-wireless-device \
    --id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Connecting devices and gateways to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan.html) in the *AWS IoT Developers Guide*.
+  For API details, see [DeleteWirelessDevice](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/delete-wireless-device.html) in *AWS CLI Command Reference*.

## delete-wireless-gateway-task-definition

<a name="iot-wireless_DeleteWirelessGatewayTaskDefinition_cli_topic"></a>

The following code example shows how to use delete-wireless-gateway-task-definition.

AWS CLI
To delete a wireless gateway task definition
The following delete-wireless-gateway-task-definition example deletes the wireless gateway task definition that you created with the following ID.

```
aws iotwireless delete-wireless-gateway-task-definition \
    --id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Connecting devices and gateways to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan.html) in the *AWS IoT Developers Guide*.
+  For API details, see [DeleteWirelessGatewayTaskDefinition](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/delete-wireless-gateway-task-definition.html) in *AWS CLI Command Reference*.

## delete-wireless-gateway-task

<a name="iot-wireless_DeleteWirelessGatewayTask_cli_topic"></a>

The following code example shows how to use delete-wireless-gateway-task.

AWS CLI
To delete a wireless gateway task
The following delete-wireless-gateway-task example deletes the wireless gateway task that has the specified ID.

```
aws iotwireless delete-wireless-gateway-task \
    --id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Connecting devices and gateways to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan.html) in the *AWS IoT Developers Guide*.
+  For API details, see [DeleteWirelessGatewayTask](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/delete-wireless-gateway-task.html) in *AWS CLI Command Reference*.
