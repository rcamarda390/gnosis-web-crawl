---
title: "AWS IoT Wireless examples using AWS CLI: get-service-profile"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot-wireless_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Wireless examples using AWS CLI: get-service-profile."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples-10.md
---

# AWS IoT Wireless examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot-wireless_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Wireless examples using AWS CLI: get-service-profile.

## get-service-profile

<a name="iot-wireless_GetServiceProfile_cli_topic"></a>

The following code example shows how to use get-service-profile.

AWS CLI
To get information about a service profile
The following get-service-profile example gets information about the service profile with the specified ID that you created.

```
aws iotwireless get-service-profile \
    --id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
Output:

```
{
    "Arn": "arn:aws:iotwireless:us-west-2:123456789012:ServiceProfile/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "LoRaWAN": {
        "HrAllowed": false,
        "NwkGeoLoc": false,
        "DrMax": 15,
        "UlBucketSize": 4096,
        "PrAllowed": false,
        "ReportDevStatusBattery": false,
        "DrMin": 0,
        "DlRate": 60,
        "AddGwMetadata": false,
        "ReportDevStatusMargin": false,
        "MinGwDiversity": 1,
        "RaAllowed": false,
        "DlBucketSize": 4096,
        "DevStatusReqFreq": 24,
        "TargetPer": 5,
        "UlRate": 60
    }
}
```
For more information, see [Add profiles to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan-define-profiles.html) in the *AWS IoT Developers Guide*.
+  For API details, see [GetServiceProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/get-service-profile.html) in *AWS CLI Command Reference*.

## get-wireless-device-statistics

<a name="iot-wireless_GetWirelessDeviceStatistics_cli_topic"></a>

The following code example shows how to use get-wireless-device-statistics.

AWS CLI
To get operating information about a wireless device
The following get-wireless-device-statistics example gets operating information about a wireless device.

```
aws iotwireless get-wireless-device-statistics \
    --wireless-device-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
Output:

```
{
    "WirelessDeviceId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Connecting devices and gateways to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan.html) in the *AWS IoT Developers Guide*.
+  For API details, see [GetWirelessDeviceStatistics](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/get-wireless-device-statistics.html) in *AWS CLI Command Reference*.

## get-wireless-device

<a name="iot-wireless_GetWirelessDevice_cli_topic"></a>

The following code example shows how to use get-wireless-device.

AWS CLI
To get information about the wireless device
The following get-wireless-device example lists the available widgets in your AWS account.

```
aws iotwireless get-wireless-device \
    --identifier {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --identifier-type {{WirelessDeviceID}}
```
Output:

```
{
    "Name": "myLoRaWANDevice",
    "ThingArn": "arn:aws:iot:us-west-2:123456789012:thing/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "DestinationName": "IoTWirelessDestination",
    "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "ThingName": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "Type": "LoRaWAN",
    "LoRaWAN": {
        "DeviceProfileId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
        "ServiceProfileId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
        "OtaaV1_1": {
            "AppKey": "3f4ca100e2fc675ea123f4eb12c4a012",
            "JoinEui": "b4c231a359bc2e3d",
            "NwkKey": "01c3f004a2d6efffe32c4eda14bcd2b4"
        },
        "DevEui": "ac12efc654d23fc2"
    },
    "Arn": "arn:aws:iotwireless:us-west-2:123456789012:WirelessDevice/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "Description": "My LoRaWAN wireless device"
}
```
For more information, see [Connecting devices and gateways to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan.html) in the *AWS IoT Developers Guide*.
+  For API details, see [GetWirelessDevice](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/get-wireless-device.html) in *AWS CLI Command Reference*.
