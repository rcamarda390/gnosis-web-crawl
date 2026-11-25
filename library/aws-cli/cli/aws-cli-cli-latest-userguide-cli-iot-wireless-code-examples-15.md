---
title: "AWS IoT Wireless examples using AWS CLI: tag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot-wireless_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Wireless examples using AWS CLI: tag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples-16.md
---

# AWS IoT Wireless examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot-wireless_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Wireless examples using AWS CLI: tag-resource.

## tag-resource

<a name="iot-wireless_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To specify a tag key and value for a resource
The following tag-resource example tags the wireless destination IoTWirelessDestination with the key MyTag and value MyValue.

```
aws iotwireless tag-resource \
    --resource-arn {{"arn:aws:iotwireless:us-west-2:123456789012:Destination/IoTWirelessDestination"}} \
    --tags Key="MyTag",Value="MyValue"
```
This command produces no output.
For more information, see [Tagging your AWS IoT Wireless resources](https://docs.aws.amazon.com/iot-wireless/latest/developerguide/tagging-iotwireless.html) in the *AWS IoT Developers Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/tag-resource.html) in *AWS CLI Command Reference*.

## test-wireless-device

<a name="iot-wireless_TestWirelessDevice_cli_topic"></a>

The following code example shows how to use test-wireless-device.

AWS CLI
To test the wireless device
The following test-wireless-device example sends uplink data of Hello to a device with specified ID.

```
aws iotwireless test-wireless-device \
    --id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
Output:

```
{
    "Result": "Test succeeded. one message is sent with payload: hello"
}
```
For more information, see [Connecting devices and gateways to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan.html) in the *AWS IoT Developers Guide*.
+  For API details, see [TestWirelessDevice](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/test-wireless-device.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="iot-wireless_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove one or more tags from a resource
The following untag-resource example removes the tag MyTag and its value from the wireless destination IoTWirelessDestination.

```
aws iotwireless untag-resource \
    --resource-arn {{"arn:aws:iotwireless:us-west-2:123456789012:Destination/IoTWirelessDestination"}} \
    --tag-keys {{"MyTag"}}
```
This command produces no output.
For more information, see [Tagging your AWS IoT Wireless resources](https://docs.aws.amazon.com/iot-wireless/latest/developerguide/tagging-iotwireless.html) in the *AWS IoT Developers Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/untag-resource.html) in *AWS CLI Command Reference*.

## update-destination

<a name="iot-wireless_UpdateDestination_cli_topic"></a>

The following code example shows how to use update-destination.

AWS CLI
To update the properties of a destination
The following update-destination example updates the description property of a wireless destination.

```
aws iotwireless update-destination \
    --name {{"IoTWirelessDestination"}} \
    --description {{"Destination for messages processed using IoTWirelessRule"}}
```
This command produces no output.
For more information, see [Add destinations to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan-create-destinations.html) in the *AWS IoT Developers Guide*.
+  For API details, see [UpdateDestination](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/update-destination.html) in *AWS CLI Command Reference*.
