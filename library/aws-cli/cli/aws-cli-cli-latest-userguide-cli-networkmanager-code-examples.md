---
title: "Network Manager examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkmanager_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Network Manager examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkmanager-code-examples-2.md
---

# Network Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkmanager_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Network Manager examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Network Manager.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## associate-customer-gateway

<a name="networkmanager_AssociateCustomerGateway_cli_topic"></a>

The following code example shows how to use associate-customer-gateway.

AWS CLI
To associate a customer gateway
The following associate-customer-gateway example associates customer gateway cgw-11223344556677889 in the specified global network with device device-07f6fd08867abc123.

```
aws networkmanager associate-customer-gateway \
    --customer-gateway-arn {{arn:aws:ec2:us-west-2:123456789012:customer-gateway/cgw-11223344556677889}} \
    --global-network-id {{global-network-01231231231231231}} \
    --device-id {{device-07f6fd08867abc123}}
```
Output:

```
{
    "CustomerGatewayAssociation": {
        "CustomerGatewayArn": "arn:aws:ec2:us-west-2:123456789012:customer-gateway/cgw-11223344556677889",
        "GlobalNetworkId": "global-network-01231231231231231",
        "DeviceId": "device-07f6fd08867abc123",
        "State": "PENDING"
    }
}
```
For more information, see [Gateway associations in AWS Global Networks for Transit Gateways](https://docs.aws.amazon.com/network-manager/latest/tgwnm/gw-association.html) in the *Transit Gateway Network Manager Guide*.
+  For API details, see [AssociateCustomerGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkmanager/associate-customer-gateway.html) in *AWS CLI Command Reference*.

## associate-link

<a name="networkmanager_AssociateLink_cli_topic"></a>

The following code example shows how to use associate-link.

AWS CLI
To associate a link
The following associate-link example associates link link-11112222aaaabbbb1 with device device-07f6fd08867abc123. The link and device are in the specified global network.

```
aws networkmanager associate-link \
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
        "LinkAssociationState": "PENDING"
    }
}
```
For more information, see [Associate or disassociate a device link using AWS Network Manager](https://docs.aws.amazon.com/network-manager/latest/tgwnm/nm-device-link-associate.html) in the *Transit Gateway Network Manager Guide*.
+  For API details, see [AssociateLink](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkmanager/associate-link.html) in *AWS CLI Command Reference*.
