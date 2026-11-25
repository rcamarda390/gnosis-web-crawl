---
title: "Network Manager examples using AWS CLI: tag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkmanager_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Network Manager examples using AWS CLI: tag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkmanager-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkmanager-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkmanager-code-examples-13.md
---

# Network Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkmanager_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Network Manager examples using AWS CLI: tag-resource.

## tag-resource

<a name="networkmanager_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To apply tags to a resource
The following tag-resource example applies the tag Network=Northeast to the device device-07f6fd08867abc123.

```
aws networkmanager tag-resource \
    --resource-arn {{arn:aws:networkmanager::123456789012:device/global-network-01231231231231231/device-07f6fd08867abc123}} \
    --tags {{Key=Network,Value=Northeast}}
```
This command produces no output.
For more information, see [Resource tags in AWS Global Networks for Transit Gateways](https://docs.aws.amazon.com/network-manager/latest/tgwnm/gnw-tagging.html) in the *AWS Global Networks for Transit Gateways User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkmanager/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="networkmanager_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove tags from a resource
The following untag-resource example removes the tag with the key Network from the device device-07f6fd08867abc123.

```
aws networkmanager untag-resource \
    --resource-arn {{arn:aws:networkmanager::123456789012:device/global-network-01231231231231231/device-07f6fd08867abc123}} \
    --tag-keys {{Network}}
```
This command produces no output.
For more information, see [Resource tags in AWS Global Networks for Transit Gateways](https://docs.aws.amazon.com/network-manager/latest/tgwnm/gnw-tagging.html) in the *AWS Global Networks for Transit Gateways User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkmanager/untag-resource.html) in *AWS CLI Command Reference*.

## update-device

<a name="networkmanager_UpdateDevice_cli_topic"></a>

The following code example shows how to use update-device.

AWS CLI
To update a device
The following update-device example updates device device-07f6fd08867abc123 by specifying a site ID for the device.

```
aws networkmanager update-device \
    --global-network-id {{global-network-01231231231231231}} \
    --device-id {{device-07f6fd08867abc123}} \
    --site-id {{site-444555aaabbb11223}}
```
Output:

```
{
    "Device": {
        "DeviceId": "device-07f6fd08867abc123",
        "DeviceArn": "arn:aws:networkmanager::123456789012:device/global-network-01231231231231231/device-07f6fd08867abc123",
        "GlobalNetworkId": "global-network-01231231231231231",
        "Description": "NY office device",
        "Type": "Office device",
        "Vendor": "anycompany",
        "Model": "abcabc",
        "SerialNumber": "1234",
        "SiteId": "site-444555aaabbb11223",
        "CreatedAt": 1575554005.0,
        "State": "UPDATING"
    }
}
```
For more information, see [Devices in AWS Global Networks for Transit Gateways](https://docs.aws.amazon.com/network-manager/latest/tgwnm/nm-devices.html) in the *Transit Gateway Network Manager Guide*.
+  For API details, see [UpdateDevice](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkmanager/update-device.html) in *AWS CLI Command Reference*.
