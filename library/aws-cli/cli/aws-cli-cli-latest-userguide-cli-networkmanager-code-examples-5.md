---
title: "Network Manager examples using AWS CLI: delete-core-network"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkmanager_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Network Manager examples using AWS CLI: delete-core-network."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkmanager-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkmanager-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkmanager-code-examples-6.md
---

# Network Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkmanager_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Network Manager examples using AWS CLI: delete-core-network.

## delete-core-network

<a name="networkmanager_DeleteCoreNetwork_cli_topic"></a>

The following code example shows how to use delete-core-network.

AWS CLI
To delete a core network
The following delete-core-network example deletes a core network from a Cloud WAN global network.

```
aws networkmanager delete-core-network \
    --core-network-id {{core-network-0fab62fe438d94db6}}
```
Output:

```
{
    "CoreNetwork": {
        "GlobalNetworkId": "global-network-0d59060f16a73bc41",
        "CoreNetworkId": "core-network-0fab62fe438d94db6",
        "Description": "Main headquarters location",
        "CreatedAt": "2021-12-09T18:31:11+00:00",
        "State": "DELETING",
        "Segments": [
            {
                "Name": "dev",
                "EdgeLocations": [
                    "us-west-2"
                ],
                "SharedSegments": []
            }
        ],
        "Edges": [
            {
                "EdgeLocation": "us-west-2",
                "Asn": 64512,
                "InsideCidrBlocks": []
            }
        ]
    }
}
```
For more information, see [Core networks](https://docs.aws.amazon.com/vpc/latest/cloudwan/cloudwan-networks-working-with.html) in the *Cloud WAN User Guide*.
+  For API details, see [DeleteCoreNetwork](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkmanager/delete-core-network.html) in *AWS CLI Command Reference*.

## delete-device

<a name="networkmanager_DeleteDevice_cli_topic"></a>

The following code example shows how to use delete-device.

AWS CLI
To delete a device
The following delete-device example deletes the specified device from the specified global network.

```
aws networkmanager delete-device \
    --global-network-id {{global-network-01231231231231231}} \
    --device-id {{device-07f6fd08867abc123}}
```
Output:

```
{
    "Device": {
        "DeviceId": "device-07f6fd08867abc123",
        "DeviceArn": "arn:aws:networkmanager::123456789012:device/global-network-01231231231231231/device-07f6fd08867abc123",
        "GlobalNetworkId": "global-network-01231231231231231",
        "Description": "New York office device",
        "Type": "office device",
        "Vendor": "anycompany",
        "Model": "abcabc",
        "SerialNumber": "1234",
        "SiteId": "site-444555aaabbb11223",
        "CreatedAt": 1575554005.0,
        "State": "DELETING"
    }
}
```
For more information, see [Devices in AWS Global Networks for Transit Gateways](https://docs.aws.amazon.com/network-manager/latest/tgwnm/nm-devices.html) in the *Transit Gateway Network Manager Guide*.
+  For API details, see [DeleteDevice](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkmanager/delete-device.html) in *AWS CLI Command Reference*.

## delete-global-network

<a name="networkmanager_DeleteGlobalNetwork_cli_topic"></a>

The following code example shows how to use delete-global-network.

AWS CLI
To delete a global network
The following delete-global-network example deletes a global network.

```
aws networkmanager delete-global-network \
    --global-network-id {{global-network-052bedddccb193b6b}}
```
Output:

```
{
    "GlobalNetwork": {
        "GlobalNetworkId": "global-network-052bedddccb193b6b",
        "GlobalNetworkArn": "arn:aws:networkmanager::123456789012:global-network/global-network-052bedddccb193b6b",
        "CreatedAt": "2021-12-09T18:19:12+00:00",
        "State": "DELETING"
    }
}
```
For more information, see [Global networks in AWS Global Networks for Transit Gateways](https://docs.aws.amazon.com/network-manager/latest/tgwnm/global-networks.html) in the *AWS Global Networks for Transit Gateways User Guide*.
+  For API details, see [DeleteGlobalNetwork](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkmanager/delete-global-network.html) in *AWS CLI Command Reference*.
