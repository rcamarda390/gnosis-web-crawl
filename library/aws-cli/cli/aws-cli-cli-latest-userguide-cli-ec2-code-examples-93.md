---
title: "Amazon EC2 examples using AWS CLI: delete-transit-gateway-prefix-list-reference"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: delete-transit-gateway-prefix-list-reference."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-92.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-94.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: delete-transit-gateway-prefix-list-reference.

## delete-transit-gateway-prefix-list-reference

<a name="ec2_DeleteTransitGatewayPrefixListReference_cli_topic"></a>

The following code example shows how to use delete-transit-gateway-prefix-list-reference.

AWS CLI
To delete a prefix list reference
The following delete-transit-gateway-prefix-list-reference example deletes the specified prefix list reference.

```
aws ec2 delete-transit-gateway-prefix-list-reference \
    --transit-gateway-route-table-id {{tgw-rtb-0123456789abcd123}} \
    --prefix-list-id {{pl-11111122222222333}}
```
Output:

```
{
    "TransitGatewayPrefixListReference": {
        "TransitGatewayRouteTableId": "tgw-rtb-0123456789abcd123",
        "PrefixListId": "pl-11111122222222333",
        "PrefixListOwnerId": "123456789012",
        "State": "deleting",
        "Blackhole": false,
        "TransitGatewayAttachment": {
            "TransitGatewayAttachmentId": "tgw-attach-aabbccddaabbccaab",
            "ResourceType": "vpc",
            "ResourceId": "vpc-1122334455aabbccd"
        }
    }
}
```
For more information, see [Delete a prefix list reference in AWS Transit Gateway](https://docs.aws.amazon.com/vpc/latest/tgw/delete-prefix-list-reference.html) in the *Transit Gateways Guide*.
+  For API details, see [DeleteTransitGatewayPrefixListReference](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-transit-gateway-prefix-list-reference.html) in *AWS CLI Command Reference*.

## delete-transit-gateway-route-table

<a name="ec2_DeleteTransitGatewayRouteTable_cli_topic"></a>

The following code example shows how to use delete-transit-gateway-route-table.

AWS CLI
To delete a transit gateway route table
The following delete-transit-gateway-route-table example deletes the specified transit gateway route table.

```
aws ec2  delete-transit-gateway-route-table \
    --transit-gateway-route-table-id {{tgw-rtb-0b6f6aaa01EXAMPLE}}
```
Output:

```
{
    "TransitGatewayRouteTable": {
        "TransitGatewayRouteTableId": "tgw-rtb-0b6f6aaa01EXAMPLE",
        "TransitGatewayId": "tgw-02f776b1a7EXAMPLE",
        "State": "deleting",
        "DefaultAssociationRouteTable": false,
        "DefaultPropagationRouteTable": false,
        "CreationTime": "2019-07-17T20:27:26.000Z"
    }
}
```
For more information, see [Delete a transit gateway route table](https://docs.aws.amazon.com/vpc/latest/tgw/delete-tgw-route-table.html) in the *Transit Gateways Guide*.
+  For API details, see [DeleteTransitGatewayRouteTable](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-transit-gateway-route-table.html) in *AWS CLI Command Reference*.

## delete-transit-gateway-route

<a name="ec2_DeleteTransitGatewayRoute_cli_topic"></a>

The following code example shows how to use delete-transit-gateway-route.

AWS CLI
To delete a CIDR block from a route table
The following delete-transit-gateway-route example deletes the CIDR block from the specified transit gateway route table.

```
aws ec2 delete-transit-gateway-route \
    --transit-gateway-route-table-id {{tgw-rtb-0b6f6aaa01EXAMPLE}} \
    --destination-cidr-block {{10.0.2.0/24}}
```
Output:

```
{
    "Route": {
        "DestinationCidrBlock": "10.0.2.0/24",
        "TransitGatewayAttachments": [
            {
                "ResourceId": "vpc-0065acced4EXAMPLE",
                "TransitGatewayAttachmentId": "tgw-attach-0b5968d3b6EXAMPLE",
                "ResourceType": "vpc"
            }
        ],
        "Type": "static",
        "State": "deleted"
    }
}
```
For more information, see [Delete a static route](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-delete-static-route.html) in the *Transit Gateways Guide*.
+  For API details, see [DeleteTransitGatewayRoute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-transit-gateway-route.html) in *AWS CLI Command Reference*.
