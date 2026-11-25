---
title: "AWS IoT Wireless examples using AWS CLI: create-wireless-gateway-task"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot-wireless_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Wireless examples using AWS CLI: create-wireless-gateway-task."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples-5.md
---

# AWS IoT Wireless examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot-wireless_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Wireless examples using AWS CLI: create-wireless-gateway-task.

## create-wireless-gateway-task

<a name="iot-wireless_CreateWirelessGatewayTask_cli_topic"></a>

The following code example shows how to use create-wireless-gateway-task.

AWS CLI
To create the task for a wireless gateway
The following create-wireless-gateway-task example creates a task for a wireless gateway.

```
aws iotwireless create-wireless-gateway-task \
    --id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --wireless-gateway-task-definition-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"}}
```
Output:

```
{
    "WirelessGatewayTaskDefinitionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "Status": "Success"
}
```
For more information, see [Connecting devices and gateways to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan.html) in the *AWS IoT Developers Guide*.
+  For API details, see [CreateWirelessGatewayTask](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/create-wireless-gateway-task.html) in *AWS CLI Command Reference*.

## create-wireless-gateway

<a name="iot-wireless_CreateWirelessGateway_cli_topic"></a>

The following code example shows how to use create-wireless-gateway.

AWS CLI
To create a wireless gateway
The following create-wireless-gateway example creates a wireless LoRaWAN device gateway.

```
aws iotwireless create-wireless-gateway \
    --lorawan GatewayEui="a1b2c3d4567890ab",RfRegion="US915" \
    --name {{"myFirstLoRaWANGateway"}} \
    --description {{"Using my first LoRaWAN gateway"}}
```
Output:

```
{
    "Arn": "arn:aws:iotwireless:us-west-2:123456789012:WirelessGateway/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Connecting devices and gateways to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan.html) in the *AWS IoT Developers Guide*.
+  For API details, see [CreateWirelessGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/create-wireless-gateway.html) in *AWS CLI Command Reference*.

## delete-destination

<a name="iot-wireless_DeleteDestination_cli_topic"></a>

The following code example shows how to use delete-destination.

AWS CLI
To delete an IoT wireless destination
The following delete-destination example deletes the wireless destination resource with the name IoTWirelessDestination that you created.

```
aws iotwireless delete-destination \
    --name {{"IoTWirelessDestination"}}
```
This command produces no output.
For more information, see [Add destinations to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan-create-destinations.html) in the *AWS IoT Developers Guide*.
+  For API details, see [DeleteDestination](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/delete-destination.html) in *AWS CLI Command Reference*.

## delete-device-profile

<a name="iot-wireless_DeleteDeviceProfile_cli_topic"></a>

The following code example shows how to use delete-device-profile.

AWS CLI
To delete a device profile
The following delete-device-profile example deletes a device profile with the specified ID that you created.

```
aws iotwireless delete-device-profile \
    --id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Add profiles to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan-define-profiles.html) in the *AWS IoT Developers Guide*.
+  For API details, see [DeleteDeviceProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/delete-device-profile.html) in *AWS CLI Command Reference*.
