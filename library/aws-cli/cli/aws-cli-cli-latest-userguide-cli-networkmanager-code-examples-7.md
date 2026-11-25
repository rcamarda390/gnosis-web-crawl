---
title: "Network Manager examples using AWS CLI: describe-global-networks"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkmanager_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Network Manager examples using AWS CLI: describe-global-networks."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkmanager-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkmanager-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkmanager-code-examples-8.md
---

# Network Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkmanager_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Network Manager examples using AWS CLI: describe-global-networks.

## describe-global-networks

<a name="networkmanager_DescribeGlobalNetworks_cli_topic"></a>

The following code example shows how to use describe-global-networks.

AWS CLI
To describe your global networks
The following describe-global-networks example describes all of your global networks in your account.

```
aws networkmanager describe-global-networks
```
Output:

```
{
    "GlobalNetworks": [
        {
            "GlobalNetworkId": "global-network-01231231231231231",
            "GlobalNetworkArn": "arn:aws:networkmanager::123456789012:global-network/global-network-01231231231231231",
            "Description": "Company 1 global network",
            "CreatedAt": 1575553525.0,
            "State": "AVAILABLE"
        }
    ]
}
```
For more information, see [Global networks in AWS Global Networks for Transit Gateways](https://docs.aws.amazon.com/network-manager/latest/tgwnm/global-networks.html) in the *AWS Global Networks for Transit Gateways User Guide*.
+  For API details, see [DescribeGlobalNetworks](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkmanager/describe-global-networks.html) in *AWS CLI Command Reference*.

## disassociate-customer-gateway

<a name="networkmanager_DisassociateCustomerGateway_cli_topic"></a>

The following code example shows how to use disassociate-customer-gateway.

AWS CLI
To disassociate a customer gateway
The following disassociate-customer-gateway example disassociates the specified customer gateway (cgw-11223344556677889) from the specified global network.

```
aws networkmanager disassociate-customer-gateway \
    --global-network-id {{global-network-01231231231231231}} \
    --customer-gateway-arn {{arn:aws:ec2:us-west-2:123456789012:customer-gateway/cgw-11223344556677889}}
```
Output:

```
{
    "CustomerGatewayAssociation": {
        "CustomerGatewayArn": "arn:aws:ec2:us-west-2:123456789012:customer-gateway/cgw-11223344556677889",
        "GlobalNetworkId": "global-network-01231231231231231",
        "DeviceId": "device-07f6fd08867abc123",
        "State": "DELETING"
    }
}
```
For more information, see [Gateway associations in AWS Global Networks for Transit Gateways](https://docs.aws.amazon.com/network-manager/latest/tgwnm/gw-association.html) in the *Transit Gateway Network Manager Guide*.
+  For API details, see [DisassociateCustomerGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkmanager/disassociate-customer-gateway.html) in *AWS CLI Command Reference*.

## disassociate-link

<a name="networkmanager_DisassociateLink_cli_topic"></a>

The following code example shows how to use disassociate-link.

AWS CLI
To disassociate a link
The following disassociate-link example disassociates the specified link from device device-07f6fd08867abc123 in the specified global network.

```
aws networkmanager disassociate-link \
    --global-network-id {{global-network-01231231231231231}} \
    --device-id {{device-07f6fd08867abc123}} \
    --link-id {{link-11112222aaaabbbb1}}
```
Output:

```
{
    "LinkAssociation": {
        "GlobalNetworkId": "global-network-01231231231231231",
        "DeviceId": "device-07f6fd08867abc123",
        "LinkId": "link-11112222aaaabbbb1",
        "LinkAssociationState": "DELETING"
    }
}
```
For more information, see [Associate or disassociate a device link using AWS Network Manager](https://docs.aws.amazon.com/network-manager/latest/tgwnm/nm-device-link-associate.html) in the *Transit Gateway Network Manager Guide*.
+  For API details, see [DisassociateLink](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkmanager/disassociate-link.html) in *AWS CLI Command Reference*.
