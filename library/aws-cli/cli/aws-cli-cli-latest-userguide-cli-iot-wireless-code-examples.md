---
title: "AWS IoT Wireless examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot-wireless_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Wireless examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-wireless-code-examples-2.md
---

# AWS IoT Wireless examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot-wireless_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Wireless examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with AWS IoT Wireless.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## associate-aws-account-with-partner-account

<a name="iot-wireless_AssociateAwsAccountWithPartnerAccount_cli_topic"></a>

The following code example shows how to use associate-aws-account-with-partner-account.

AWS CLI
To associate a partner account with your AWS account
The following associate-aws-account-with-partner-account example associates the following Sidewalk account credentials with your AWS account.

```
aws iotwireless associate-aws-account-with-partner-account \
    --sidewalk AmazonId="12345678901234",AppServerPrivateKey="a123b45c6d78e9f012a34cd5e6a7890b12c3d45e6f78a1b234c56d7e890a1234"
```
Output:

```
{
    "Sidewalk": {
        "AmazonId": "12345678901234",
        "AppServerPrivateKey": "a123b45c6d78e9f012a34cd5e6a7890b12c3d45e6f78a1b234c56d7e890a1234"
    }
}
```
For more information, see [Amazon Sidewalk Integration for AWS IoT Core](https://docs.aws.amazon.com/iot/latest/developerguide/iot-sidewalk.html) in the *AWS IoT Developers Guide*.
+  For API details, see [AssociateAwsAccountWithPartnerAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/associate-aws-account-with-partner-account.html) in *AWS CLI Command Reference*.

## associate-wireless-device-with-thing

<a name="iot-wireless_AssociateWirelessDeviceWithThing_cli_topic"></a>

The following code example shows how to use associate-wireless-device-with-thing.

AWS CLI
To associate a thing to a wireless device
The following associate-wireless-device-with-thing example associates a thing to your wireless device that has the specified ID.

```
aws iotwireless associate-wireless-device-with-thing \
    --id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --thing-arn {{"arn:aws:iot:us-west-2:123456789012:thing/MyIoTWirelessThing"}}
```
This command produces no output.
For more information, see [Add your gateways and wireless devices to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan-onboard-devices.html) in the *AWS IoT Developers Guide*.
+  For API details, see [AssociateWirelessDeviceWithThing](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/associate-wireless-device-with-thing.html) in *AWS CLI Command Reference*.

## associate-wireless-gateway-with-certificate

<a name="iot-wireless_AssociateWirelessGatewayWithCertificate_cli_topic"></a>

The following code example shows how to use associate-wireless-gateway-with-certificate.

AWS CLI
To associate the certificate with the wireless gateway
The following associate-wireless-gateway-with-certificate example associates a wireless gateway with a certificate.

```
aws iotwireless associate-wireless-gateway-with-certificate \
    --id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --iot-certificate-id {{"a123b45c6d78e9f012a34cd5e6a7890b12c3d45e6f78a1b234c56d7e890a1234"}}
```
Output:

```
{
    "IotCertificateId": "a123b45c6d78e9f012a34cd5e6a7890b12c3d45e6f78a1b234c56d7e890a1234"
}
```
For more information, see [Add your gateways and wireless devices to AWS IoT Core for LoRaWAN](https://docs.aws.amazon.com/iot/latest/developerguide/connect-iot-lorawan-onboard-devices.html) in the *AWS IoT Developers Guide*.
+  For API details, see [AssociateWirelessGatewayWithCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotwireless/associate-wireless-gateway-with-certificate.html) in *AWS CLI Command Reference*.
