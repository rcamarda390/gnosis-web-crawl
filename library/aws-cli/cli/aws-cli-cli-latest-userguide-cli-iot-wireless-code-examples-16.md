---
title: "AWS IoT Wireless examples using AWS CLI: update-partner-account"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot-wireless_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Wireless examples using AWS CLI: update-partner-account."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples-15.md
---

# AWS IoT Wireless examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot-wireless_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Wireless examples using AWS CLI: update-partner-account.

## update-partner-account

<a name="iot-wireless_UpdatePartnerAccount_cli_topic"></a>

The following code example shows how to use update-partner-account.

AWS CLI
To update the properties of a partner account
The following update-partner-account example updates the AppServerPrivateKey for the account that has the specified ID.

```
aws iotwireless update-partner-account \
    --partner-account-id {{"78965678771228"}} \
    --partner-type {{"Sidewalk"}} \
    --sidewalk AppServerPrivateKey="f798ab4899346a88599180fee9e14fa1ada7b6df989425b7c6d2146dd6c815bb"
```
This command produces no output.
For more information, see [Amazon Sidewalk Integration for AWS IoT Core](https://docs.aws.amazon.com/iot/latest/developerguide/iot-sidewalk.html) in the *AWS IoT Developers Guide*.
+  For API details, see [UpdatePartnerAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/update-partner-account.html) in *AWS CLI Command Reference*.

## update-wireless-device

<a name="iot-wireless_UpdateWirelessDevice_cli_topic"></a>

The following code example shows how to use update-wireless-device.

AWS CLI
To update the properties of a wireless device
The following update-wireless-device example updates the properties of a wireless device registered to your AWS account.

```
aws iotwireless update-wireless-device \
    --id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --destination-name {{IoTWirelessDestination2}} \
    --description {{"Using my first LoRaWAN device"}}
```
This command produces no output.
For more information, see [Connecting devices and gateways to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan.html) in the *AWS IoT Developers Guide*.
+  For API details, see [UpdateWirelessDevice](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/update-wireless-device.html) in *AWS CLI Command Reference*.

## update-wireless-gateway

<a name="iot-wireless_UpdateWirelessGateway_cli_topic"></a>

The following code example shows how to use update-wireless-gateway.

AWS CLI
To update the wireless gateway
The following update-wireless-gateway example updates the description of your wireless gateway.

```
aws iotwireless update-wireless-gateway \
    --id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --description {{"Using my LoRaWAN gateway"}}
```
This command produces no output.
For more information, see [Connecting devices and gateways to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan.html) in the *AWS IoT Developers Guide*.
+  For API details, see [UpdateWirelessGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/update-wireless-gateway.html) in *AWS CLI Command Reference*.
