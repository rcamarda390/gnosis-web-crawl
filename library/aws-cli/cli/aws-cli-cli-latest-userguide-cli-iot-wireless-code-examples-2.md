---
title: "AWS IoT Wireless examples using AWS CLI: associate-wireless-gateway-with-thing"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot-wireless_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Wireless examples using AWS CLI: associate-wireless-gateway-with-thing."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples-3.md
---

# AWS IoT Wireless examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot-wireless_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Wireless examples using AWS CLI: associate-wireless-gateway-with-thing.

## associate-wireless-gateway-with-thing

<a name="iot-wireless_AssociateWirelessGatewayWithThing_cli_topic"></a>

The following code example shows how to use associate-wireless-gateway-with-thing.

AWS CLI
To associate a thing to a wireless gateway
The following associate-wireless-gateway-with-thing example associates a thing to a wireless gateway.

```
aws iotwireless associate-wireless-gateway-with-thing \
    --id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --thing-arn {{"arn:aws:iot:us-west-2:123456789012:thing/MyIoTWirelessThing"}}
```
This command produces no output.
For more information, see [Add your gateways and wireless devices to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan-onboard-devices.html) in the *AWS IoT Developers Guide*.
+  For API details, see [AssociateWirelessGatewayWithThing](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/associate-wireless-gateway-with-thing.html) in *AWS CLI Command Reference*.

## create-destination

<a name="iot-wireless_CreateDestination_cli_topic"></a>

The following code example shows how to use create-destination.

AWS CLI
To create an IoT wireless destination
The following create-destination example creates a destination for mapping a device message to an AWS IoT rule. Before you run this command, you must have created an IAM role that gives AWS IoT Core for LoRaWAN the permissions necessary to send data to the AWS IoT rule.

```
aws iotwireless create-destination \
    --name {{IoTWirelessDestination}} \
    --expression-type {{RuleName}} \
    --expression {{IoTWirelessRule}} \
    --role-arn {{arn:aws:iam::123456789012:role/IoTWirelessDestinationRole}}
```
Output:

```
{
    "Arn": "arn:aws:iotwireless:us-west-2:123456789012:Destination/IoTWirelessDestination",
    "Name": "IoTWirelessDestination"
}
```
For more information, see [Add destinations to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan-create-destinations.html) in the *AWS IoT Developers Guide*.
+  For API details, see [CreateDestination](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/create-destination.html) in *AWS CLI Command Reference*.

## create-device-profile

<a name="iot-wireless_CreateDeviceProfile_cli_topic"></a>

The following code example shows how to use create-device-profile.

AWS CLI
To create a new device profile
The following create-device-profile example creates a new IoT wireless device profile.

```
aws iotwireless create-device-profile
```
Output:

```
{
    "Arn": "arn:aws:iotwireless:us-west-2:123456789012:DeviceProfile/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Add profiles to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan-define-profiles.html) in the *AWS IoT Developers Guide*.
+  For API details, see [CreateDeviceProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/create-device-profile.html) in *AWS CLI Command Reference*.

## create-service-profile

<a name="iot-wireless_CreateServiceProfile_cli_topic"></a>

The following code example shows how to use create-service-profile.

AWS CLI
To create a new service profile
The following create-service-profile example creates a new IoT wireless service profile.

```
aws iotwireless create-service-profile
```
Output:

```
{
    "Arn": "arn:aws:iotwireless:us-west-2:123456789012:ServiceProfile/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Add profiles to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan-define-profiles.html) in the *AWS IoT Developers Guide*.
+  For API details, see [CreateServiceProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/create-service-profile.html) in *AWS CLI Command Reference*.
