---
title: "Amazon EC2 examples using AWS CLI: delete-transit-gateway-multicast-domain"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: delete-transit-gateway-multicast-domain."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-91.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-93.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: delete-transit-gateway-multicast-domain.

## delete-transit-gateway-multicast-domain

<a name="ec2_DeleteTransitGatewayMulticastDomain_cli_topic"></a>

The following code example shows how to use delete-transit-gateway-multicast-domain.

AWS CLI
To delete a transit gateway multicast domain
The following delete-transit-gateway-multicast-domain example deletes the specified multicast domain.

```
aws ec2 delete-transit-gateway-multicast-domain \
    --transit-gateway-multicast-domain-id {{tgw-mcast-domain-0c4905cef7EXAMPLE}}
```
Output:

```
{
    "TransitGatewayMulticastDomain": {
        "TransitGatewayMulticastDomainId": "tgw-mcast-domain-02bb79002bEXAMPLE",
        "TransitGatewayId": "tgw-0d88d2d0d5EXAMPLE",
        "State": "deleting",
        "CreationTime": "2019-11-20T22:02:03.000Z"
    }
}
```
For more information, see [Delete a multicast domain in AWS Transit Gateway](https://docs.aws.amazon.com/vpc/latest/tgw/delete-tgw-domain.html) in the *Transit Gateways Guide*.
+  For API details, see [DeleteTransitGatewayMulticastDomain](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-transit-gateway-multicast-domain.html) in *AWS CLI Command Reference*.

## delete-transit-gateway-peering-attachment

<a name="ec2_DeleteTransitGatewayPeeringAttachment_cli_topic"></a>

The following code example shows how to use delete-transit-gateway-peering-attachment.

AWS CLI
To delete a transit gateway peering attachment
The following delete-transit-gateway-peering-attachment example deletes the specified transit gateway peering attachment.

```
aws ec2 delete-transit-gateway-peering-attachment \
    --transit-gateway-attachment-id {{tgw-attach-4455667788aabbccd}}
```
Output:

```
{
    "TransitGatewayPeeringAttachment": {
        "TransitGatewayAttachmentId": "tgw-attach-4455667788aabbccd",
        "RequesterTgwInfo": {
            "TransitGatewayId": "tgw-123abc05e04123abc",
            "OwnerId": "123456789012",
            "Region": "us-west-2"
        },
        "AccepterTgwInfo": {
            "TransitGatewayId": "tgw-11223344aabbcc112",
            "OwnerId": "123456789012",
            "Region": "us-east-2"
        },
        "State": "deleting",
        "CreationTime": "2019-12-09T11:38:31.000Z"
    }
}
```
For more information, see [Transit Gateway Peering Attachments](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-peering.html) in the *Transit Gateways Guide*.
+  For API details, see [DeleteTransitGatewayPeeringAttachment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-transit-gateway-peering-attachment.html) in *AWS CLI Command Reference*.

## delete-transit-gateway-policy-table

<a name="ec2_DeleteTransitGatewayPolicyTable_cli_topic"></a>

The following code example shows how to use delete-transit-gateway-policy-table.

AWS CLI
To delete a transit gateway policy table
The following delete-transit-gateway-policy-table example deletes the specified transit gateway policy table.

```
aws ec2 delete-transit-gateway-policy-table \
    --transit-gateway-policy-table-id {{tgw-ptb-0a16f134b78668a81}}
```
Output:

```
{
    "TransitGatewayPolicyTable": {
        "TransitGatewayPolicyTableId": "tgw-ptb-0a16f134b78668a81",
        "TransitGatewayId": "tgw-067f8505c18f0bd6e",
        "State": "deleting",
        "CreationTime": "2023-11-28T16:36:43+00:00",
        "Tags": []
    }
}
```
For more information, see [Transit gateway policy tables](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-policy-tables.html) in the *Transit Gateway User Guide*.
+  For API details, see [DeleteTransitGatewayPolicyTable](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-transit-gateway-policy-table.html) in *AWS CLI Command Reference*.
