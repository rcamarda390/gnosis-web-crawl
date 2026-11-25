---
title: "AWS IoT Wireless examples using AWS CLI: list-destinations"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot-wireless_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Wireless examples using AWS CLI: list-destinations."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples-13.md
---

# AWS IoT Wireless examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot-wireless_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Wireless examples using AWS CLI: list-destinations.

## list-destinations

<a name="iot-wireless_ListDestinations_cli_topic"></a>

The following code example shows how to use list-destinations.

AWS CLI
To list the wireless destinations
The following list-destinations example lists the available destinations registered to your AWS account.

```
aws iotwireless list-destinations
```
Output:

```
{
    "DestinationList": [
        {
            "Arn": "arn:aws:iotwireless:us-west-2:123456789012:Destination/IoTWirelessDestination",
            "Name": "IoTWirelessDestination",
            "Expression": "IoTWirelessRule",
            "Description": "Destination for messages processed using IoTWirelessRule",
            "RoleArn": "arn:aws:iam::123456789012:role/IoTWirelessDestinationRole"
        },
        {
            "Arn": "arn:aws:iotwireless:us-west-2:123456789012:Destination/IoTWirelessDestination2",
            "Name": "IoTWirelessDestination2",
            "Expression": "IoTWirelessRule2",
            "RoleArn": "arn:aws:iam::123456789012:role/IoTWirelessDestinationRole"
        }
    ]
}
```
For more information, see [Add destinations to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan-create-destinations.html) in the *AWS IoT Developers Guide*.
+  For API details, see [ListDestinations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/list-destinations.html) in *AWS CLI Command Reference*.

## list-device-profiles

<a name="iot-wireless_ListDeviceProfiles_cli_topic"></a>

The following code example shows how to use list-device-profiles.

AWS CLI
To list the device profiles
The following list-device-profiles example lists the available device profiles registered to your AWS account.

```
aws iotwireless list-device-profiles
```
Output:

```
{
    "DeviceProfileList": [
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "Arn": "arn:aws:iotwireless:us-west-2:123456789012:DeviceProfile/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
        },
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Arn": "arn:aws:iotwireless:us-west-2:123456789012:DeviceProfile/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
        }
    ]
}
```
For more information, see [Add profiles to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan-define-profiles.html) in the *AWS IoT Developers Guide*.
+  For API details, see [ListDeviceProfiles](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/list-device-profiles.html) in *AWS CLI Command Reference*.

## list-partner-accounts

<a name="iot-wireless_ListPartnerAccounts_cli_topic"></a>

The following code example shows how to use list-partner-accounts.

AWS CLI
To list the partner accounts
The following list-partner-accounts example lists the available partner accounts associated with your AWS account.

```
aws iotwireless list-partner-accounts
```
Output:

```
{
    "Sidewalk": [
        {
            "AmazonId": "78965678771228",
            "Fingerprint": "bd96d8ef66dbfd2160eb60e156849e82ad7018b8b73c1ba0b4fc65c32498ee35"
        },
        {
            "AmazonId": "89656787651228",
            "Fingerprint": "bc5e99e151c07be14be7e6603e4489c53f858b271213a36ebe3370777ba06e9b"
        }
    ]
}
```
For more information, see [Amazon Sidewalk Integration for AWS IoT Core](https://docs.aws.amazon.com/iot/latest/developerguide/iot-sidewalk.html) in the *AWS IoT Developers Guide*.
+  For API details, see [ListPartnerAccounts](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/list-partner-accounts.html) in *AWS CLI Command Reference*.
