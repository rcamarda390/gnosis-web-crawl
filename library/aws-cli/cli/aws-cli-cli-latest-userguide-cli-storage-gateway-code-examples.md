---
title: "Storage Gateway examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_storage-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Storage Gateway examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-storage-gateway-code-examples-2.md
---

# Storage Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_storage-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Storage Gateway examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Storage Gateway.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## describe-gateway-information

<a name="storage-gateway_DescribeGatewayInformation_cli_topic"></a>

The following code example shows how to use describe-gateway-information.

AWS CLI
To describe a gateway
The following describe-gateway-information example returns metadata about the specified gateway. To specify which gateway to describe, use the Amazon Resource Name (ARN) of the gateway in the command.
This example specifies a gateway with the id sgw-12A3456B in account 123456789012.

```
aws storagegateway describe-gateway-information \
    --gateway-arn {{"arn:aws:storagegateway:us-west-2:123456789012:gateway/sgw-12A3456B"}}
```
This command outputs a JSON block that contains metadata about about the gateway such as its name, network interfaces, configured time zone, and the state (whether the gateway is running or not).
Output:

```
{
    "GatewayARN": "arn:aws:storagegateway:us-west-2:123456789012:gateway/sgw-12A3456B",
    "GatewayId": "sgw-12A3456B",
    "GatewayName": "my-gateway",
    "GatewayTimezone": "GMT-8:00",
    "GatewayState": "RUNNING",
    "GatewayNetworkInterfaces": [
        {
            "Ipv4Address": "10.0.0.25"
        }
    ],
    "GatewayType": "STORED",
    "Tags": [],
    "HostEnvironment": "VMWARE",
    "EndpointType": "STANDARD"
}
```
For more information, see [Managing Your Volume Gateway](https://docs.aws.amazon.com/storagegateway/latest/vgw/managing-gateway-common.html) in the *AWS Storage Gateway Volume Gateway User Guide*.
+  For API details, see [DescribeGatewayInformation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/storagegateway/describe-gateway-information.html) in *AWS CLI Command Reference*.

## list-file-shares

<a name="storage-gateway_ListFileShares_cli_topic"></a>

The following code example shows how to use list-file-shares.

AWS CLI
To list file shares
The following list-file-shares example lists the file shares for the specified gateway.

```
aws storagegateway list-file-shares \
    --gateway-arn {{arn:aws:storagegateway:us-west-2:123456789012:gateway/sgw-FB02E292}}
```
Output:

```
{
    "FileShareInfoList": [
        {
            "FileShareType": "NFS",
            "FileShareARN": "arn:aws:storagegateway:us-west-2:123456789012:share/share-2FA12345",
            "FileShareId": "share-2FA12345",
            "FileShareStatus": "AVAILABLE",
            "GatewayARN": "arn:aws:storagegateway:us-west-2:123456789012:gateway/sgw-FB0AAAAA"
        }
    ],
    "Marker": null
}
```
For more information, see [Managing your Amazon S3 File Gateway](https://docs.aws.amazon.com/filegateway/latest/files3/managing-gateway-file.html) in the *Amazon S3 File Gateway User Guide*.
+  For API details, see [ListFileShares](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/storagegateway/list-file-shares.html) in *AWS CLI Command Reference*.
