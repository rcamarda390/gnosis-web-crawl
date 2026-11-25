---
title: "AWS IoT Wireless examples using AWS CLI: get-wireless-gateway-task-definition"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot-wireless_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Wireless examples using AWS CLI: get-wireless-gateway-task-definition."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples-12.md
---

# AWS IoT Wireless examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot-wireless_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Wireless examples using AWS CLI: get-wireless-gateway-task-definition.

## get-wireless-gateway-task-definition

<a name="iot-wireless_GetWirelessGatewayTaskDefinition_cli_topic"></a>

The following code example shows how to use get-wireless-gateway-task-definition.

AWS CLI
To get information about a wireless gateway task definition
The following get-wireless-gateway-task-definition example gets information about the wireless task definition with the specified ID.

```
aws iotwireless get-wireless-gateway-task-definition \
    --id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
Output:

```
{
    "AutoCreateTasks": true,
    "Name": "TestAutoUpdate",
    "Update":{
        "UpdateDataSource" : "s3://amzn-s3-demo-bucket/station",
        "UpdateDataRole" : "arn:aws:iam::123456789012:role/SDK_Test_Role",
        "LoRaWAN" :{
            "CurrentVersion" :{
                "PackageVersion" : "1.0.0",
                "Station" : "2.0.5",
                "Model" : "linux"
            },
            "UpdateVersion" :{
                "PackageVersion" : "1.0.1",
                "Station" : "2.0.5",
                "Model" : "minihub"
            }
        }
    }
}
```
For more information, see [Connecting devices and gateways to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan.html) in the *AWS IoT Developers Guide*.
+  For API details, see [GetWirelessGatewayTaskDefinition](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/get-wireless-gateway-task-definition.html) in *AWS CLI Command Reference*.

## get-wireless-gateway-task

<a name="iot-wireless_GetWirelessGatewayTask_cli_topic"></a>

The following code example shows how to use get-wireless-gateway-task.

AWS CLI
To get information about the wireless gateway task
The following get-wireless-gateway-task example gets information about the wireless gateway task with the specified ID.

```
aws iotwireless get-wireless-gateway-task \
    --id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
Output:

```
{
    "WirelessGatewayId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "WirelessGatewayTaskDefinitionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
    "Status": "Success"
}
```
For more information, see [Connecting devices and gateways to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan.html) in the *AWS IoT Developers Guide*.
+  For API details, see [GetWirelessGatewayTask](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/get-wireless-gateway-task.html) in *AWS CLI Command Reference*.

## get-wireless-gateway

<a name="iot-wireless_GetWirelessGateway_cli_topic"></a>

The following code example shows how to use get-wireless-gateway.

AWS CLI
To get information about a wireless gateway
The following get-wireless-gateway example gets information about the wireless gateway myFirstLoRaWANGateway.

```
aws iotwireless get-wireless-gateway \
    --identifier {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --identifier-type {{WirelessGatewayId}}
```
Output:

```
{
    "Description": "My first LoRaWAN gateway",
    "ThingArn": "arn:aws:iot:us-west-2:123456789012:thing/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "LoRaWAN": {
        "RfRegion": "US915",
        "GatewayEui": "a1b2c3d4567890ab"
    },
    "ThingName": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "Arn": "arn:aws:iotwireless:us-west-2:123456789012:WirelessGateway/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "Name": "myFirstLoRaWANGateway"
}
```
For more information, see [Connecting devices and gateways to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan.html) in the *AWS IoT Developers Guide*.
+  For API details, see [GetWirelessGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/get-wireless-gateway.html) in *AWS CLI Command Reference*.
