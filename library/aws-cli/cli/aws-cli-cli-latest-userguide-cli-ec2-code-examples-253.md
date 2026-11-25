---
title: "Amazon EC2 examples using AWS CLI: get-vpn-connection-device-sample-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: get-vpn-connection-device-sample-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-252.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-254.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: get-vpn-connection-device-sample-configuration.

## get-vpn-connection-device-sample-configuration

<a name="ec2_GetVpnConnectionDeviceSampleConfiguration_cli_topic"></a>

The following code example shows how to use get-vpn-connection-device-sample-configuration.

AWS CLI
To download a sample configuration file
The following get-vpn-connection-device-sample-configuration example downloads the specified sample configuration file. To list the gateway devices with a sample configuration file, call the get-vpn-connection-device-types command.

```
aws ec2 get-vpn-connection-device-sample-configuration \
    --vpn-connection-id {{vpn-123456789abc01234}} \
    --vpn-connection-device-type-id {{5fb390ba}}
```
Output:

```
{
    "VpnConnectionDeviceSampleConfiguration": "contents-of-the-sample-configuration-file"
}
```
For more information, see [Download the configuration file](https://docs.aws.amazon.com/vpn/latest/s2svpn/SetUpVPNConnections.html#vpn-download-config) in the *AWS Site-to-Site VPN User Guide*.
+  For API details, see [GetVpnConnectionDeviceSampleConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/get-vpn-connection-device-sample-configuration.html) in *AWS CLI Command Reference*.

## get-vpn-connection-device-types

<a name="ec2_GetVpnConnectionDeviceTypes_cli_topic"></a>

The following code example shows how to use get-vpn-connection-device-types.

AWS CLI
To list gateway devices with a sample configuration file
The following get-vpn-connection-device-types example lists the gateway devices from Palo Alto Networks that have sample configuration files.

```
aws ec2 get-vpn-connection-device-types \
    --query {{"VpnConnectionDeviceTypes[?Vendor=='Palo Alto Networks']"}}
```
Output:

```
[
    {
        "VpnConnectionDeviceTypeId": "754a6372",
        "Vendor": "Palo Alto Networks",
        "Platform": "PA Series",
        "Software": "PANOS 4.1.2+"
    },
    {
        "VpnConnectionDeviceTypeId": "9612cbed",
        "Vendor": "Palo Alto Networks",
        "Platform": "PA Series",
        "Software": "PANOS 4.1.2+ (GUI)"
    },
    {
        "VpnConnectionDeviceTypeId": "5fb390ba",
        "Vendor": "Palo Alto Networks",
        "Platform": "PA Series",
        "Software": "PANOS 7.0+"
    }
]
```
For more information, see [Download the configuration file](https://docs.aws.amazon.com/vpn/latest/s2svpn/SetUpVPNConnections.html#vpn-download-config) in the *AWS Site-to-Site VPN user Guide*.
+  For API details, see [GetVpnConnectionDeviceTypes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/get-vpn-connection-device-types.html) in *AWS CLI Command Reference*.

## import-client-vpn-client-certificate-revocation-list

<a name="ec2_ImportClientVpnClientCertificateRevocationList_cli_topic"></a>

The following code example shows how to use import-client-vpn-client-certificate-revocation-list.

AWS CLI
To import a client certificate revocation list
The following import-client-vpn-client-certificate-revocation-list example imports a client certificate revocation list to the Client VPN endpoint by specifying the location of the file on the local computer.

```
aws ec2 import-client-vpn-client-certificate-revocation-list \
    --certificate-revocation-list {{file:///path/to/crl.pem}} \
    --client-vpn-endpoint-id {{cvpn-endpoint-123456789012abcde}}
```
Contents of crl.pem:

```
-----BEGIN X509 CRL-----
MIIBpzCBkAIBATANBgkqhkiG9w0BAQsFADAUMRIwEAYDVQQDDAlFWEFNUExFQ0EX
EXAMPLECRLDATAEXAMPLECRLDATAEXAMPLECRLDATAEXAMPLECRLDATAEXAMPLE=
-----END X509 CRL-----
```
Output:

```
{
    "Return": true
}
```
For more information, see [Client Certificate Revocation Lists](https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/cvpn-working-certificates.html) in the *AWS Client VPN Administrator Guide*.
+  For API details, see [ImportClientVpnClientCertificateRevocationList](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/import-client-vpn-client-certificate-revocation-list.html) in *AWS CLI Command Reference*.
