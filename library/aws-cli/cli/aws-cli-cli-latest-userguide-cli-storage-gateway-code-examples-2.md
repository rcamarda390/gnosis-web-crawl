---
title: "Storage Gateway examples using AWS CLI: list-gateways"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_storage-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Storage Gateway examples using AWS CLI: list-gateways."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-storage-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-storage-gateway-code-examples-3.md
---

# Storage Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_storage-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Storage Gateway examples using AWS CLI: list-gateways.

## list-gateways

<a name="storage-gateway_ListGateways_cli_topic"></a>

The following code example shows how to use list-gateways.

AWS CLI
To list gateways for an account
The following list-gateways example lists all the gateways defined for an account.

```
aws storagegateway list-gateways
```
This command outputs a JSON block that contains a list of gateway Amazon Resource Names (ARNs).
Output:

```
{
    "Gateways": [
        {
            "GatewayId": "sgw-12A3456B",
            "GatewayARN": "arn:aws:storagegateway:us-west-2:123456789012:gateway/sgw-12A3456B",
            "GatewayType": "STORED",
            "GatewayOperationalState": "ACTIVE",
            "GatewayName": "my-gateway",
            "HostEnvironment": "VMWARE"
        },
        {
            "GatewayId": "sgw-23B4567C",
            "GatewayARN": "arn:aws:storagegateway:us-west-2:123456789012:gateway/sgw-23B4567C",
            "GatewayType": "CACHED",
            "GatewayOperationalState": "ACTIVE",
            "GatewayName": "my-cached-gateway",
            "HostEnvironment": "VMWARE"
        }
    ]
}
```
For more information, see [Understanding Storage Gateway Resources and Resource IDs](https://docs.aws.amazon.com/storagegateway/latest/vgw/storage-gateway-resource-id.html) in the *AWS Storage Gateway Volume Gateway User Guide*.
+  For API details, see [ListGateways](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/storagegateway/list-gateways.html) in *AWS CLI Command Reference*.

## list-volumes

<a name="storage-gateway_ListVolumes_cli_topic"></a>

The following code example shows how to use list-volumes.

AWS CLI
To list the volumes configured for a gateway
The following list-volumes example returns a list of volumes configured for the specified gateway. To specify which gateway to describe, use the Amazon Resource Name (ARN) of the gateway in the command.
This example specifies a gateway with the id sgw-12A3456B in account 123456789012.

```
aws storagegateway list-volumes \
    --gateway-arn {{"arn:aws:storagegateway:us-west-2:123456789012:gateway/sgw-12A3456B"}}
```
This command outputs a JSON block that a list of volumes that includes the type and ARN for each volume.
Output:

## list-volumes (cont. 1)

```
{
    "GatewayARN": "arn:aws:storagegateway:us-west-2:123456789012:gateway/sgw-12A3456B",
    "VolumeInfos": [
        {
            "VolumeARN": "arn:aws:storagegateway:us-west-2:123456789012:gateway/sgw-12A3456B/volume/vol-1122AABB",
            "VolumeId": "vol-1122AABB",
            "GatewayARN": "arn:aws:storagegateway:us-west-2:123456789012:gateway/sgw-12A3456B",
            "GatewayId": "sgw-12A3456B",
            "VolumeType": "STORED",
            "VolumeSizeInBytes": 10737418240,
            "VolumeAttachmentStatus": "ATTACHED"
        },
        {
            "VolumeARN": "arn:aws:storagegateway:us-west-2:123456789012:gateway/sgw-12A3456B/volume/vol-3344CCDD",
            "VolumeId": "vol-3344CCDD",
            "GatewayARN": "arn:aws:storagegateway:us-west-2:123456789012:gateway/sgw-12A3456B",
            "GatewayId": "sgw-12A3456B",
            "VolumeType": "STORED",
            "VolumeSizeInBytes": 10737418240,
            "VolumeAttachmentStatus": "ATTACHED"
        }
    ]
}
```
For more information, see [Managing Your Volume Gateway](https://docs.aws.amazon.com/storagegateway/latest/vgw/managing-gateway-common.html) in the *AWS Storage Gateway Volume Gateway User Guide*.
+  For API details, see [ListVolumes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/storagegateway/list-volumes.html) in *AWS CLI Command Reference*.
