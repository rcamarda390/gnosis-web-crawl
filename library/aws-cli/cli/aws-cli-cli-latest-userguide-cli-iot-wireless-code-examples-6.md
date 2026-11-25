---
title: "AWS IoT Wireless examples using AWS CLI: delete-wireless-gateway"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot-wireless_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Wireless examples using AWS CLI: delete-wireless-gateway."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples-7.md
---

# AWS IoT Wireless examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot-wireless_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Wireless examples using AWS CLI: delete-wireless-gateway.

## delete-wireless-gateway

<a name="iot-wireless_DeleteWirelessGateway_cli_topic"></a>

The following code example shows how to use delete-wireless-gateway.

AWS CLI
To delete a wireless gateway
The following delete-wireless-gateway example deletes a wireless gateway that has the specified ID.

```
aws iotwireless delete-wireless-gateway \
    --id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Connecting devices and gateways to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan.html) in the *AWS IoT Developers Guide*.
+  For API details, see [DeleteWirelessGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/delete-wireless-gateway.html) in *AWS CLI Command Reference*.

## disassociate-aws-account-from-partner-account

<a name="iot-wireless_DisassociateAwsAccountFromPartnerAccount_cli_topic"></a>

The following code example shows how to use disassociate-aws-account-from-partner-account.

AWS CLI
To disassociate the partner account from the AWS account
The following disassociate-aws-account-from-partner-account example disassociates a partner account from your currently associated AWS account.

```
aws iotwireless disassociate-aws-account-from-partner-account \
    --partner-account-id {{"12345678901234"}} \
    --partner-type {{"Sidewalk"}}
```
This command produces no output.
For more information, see [Add your gateways and wireless devices to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan-onboard-devices.html) in the *AWS IoT Developers Guide*.
+  For API details, see [DisassociateAwsAccountFromPartnerAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/disassociate-aws-account-from-partner-account.html) in *AWS CLI Command Reference*.

## disassociate-wireless-device-from-thing

<a name="iot-wireless_DisassociateWirelessDeviceFromThing_cli_topic"></a>

The following code example shows how to use disassociate-wireless-device-from-thing.

AWS CLI
To disassociate the thing from the wireless device
The following disassociate-wireless-device-from-thing example disassociates a wireless device from its currently associated thing.

```
aws iotwireless disassociate-wireless-device-from-thing \
    --id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Add your gateways and wireless devices to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan-onboard-devices.html) in the *AWS IoT Developers Guide*.
+  For API details, see [DisassociateWirelessDeviceFromThing](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/disassociate-wireless-device-from-thing.html) in *AWS CLI Command Reference*.

## disassociate-wireless-gateway-from-certificate

<a name="iot-wireless_DisassociateWirelessGatewayFromCertificate_cli_topic"></a>

The following code example shows how to use disassociate-wireless-gateway-from-certificate.

AWS CLI
To disassociate the certificate from the wireless gateway
The following disassociate-wireless-gateway-from-certificate example disassociates a wireless gateway from its currently associated certificate.

```
aws iotwireless disassociate-wireless-gateway-from-certificate \
    --id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Add your gateways and wireless devices to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan-onboard-devices.html) in the *AWS IoT Developers Guide*.
+  For API details, see [DisassociateWirelessGatewayFromCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/disassociate-wireless-gateway-from-certificate.html) in *AWS CLI Command Reference*.
