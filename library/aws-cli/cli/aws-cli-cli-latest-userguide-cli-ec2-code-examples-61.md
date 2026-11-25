---
title: "Amazon EC2 examples using AWS CLI: create-transit-gateway-prefix-list-reference"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: create-transit-gateway-prefix-list-reference."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-60.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-62.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: create-transit-gateway-prefix-list-reference.

## create-transit-gateway-prefix-list-reference

<a name="ec2_CreateTransitGatewayPrefixListReference_cli_topic"></a>

The following code example shows how to use create-transit-gateway-prefix-list-reference.

AWS CLI
To create a reference to a prefix list
The following create-transit-gateway-prefix-list-reference example creates a reference to the specified prefix list in the specified transit gateway route table.

```
aws ec2 create-transit-gateway-prefix-list-reference \
    --transit-gateway-route-table-id {{tgw-rtb-0123456789abcd123}} \
    --prefix-list-id {{pl-11111122222222333}} \
    --transit-gateway-attachment-id {{tgw-attach-aaaaaabbbbbb11111}}
```
Output:

```
{
    "TransitGatewayPrefixListReference": {
        "TransitGatewayRouteTableId": "tgw-rtb-0123456789abcd123",
        "PrefixListId": "pl-11111122222222333",
        "PrefixListOwnerId": "123456789012",
        "State": "pending",
        "Blackhole": false,
        "TransitGatewayAttachment": {
            "TransitGatewayAttachmentId": "tgw-attach-aaaaaabbbbbb11111",
            "ResourceType": "vpc",
            "ResourceId": "vpc-0a1b2c3d4e5f6a7b8"
        }
    }
}
```
For more information, see [Create a prefix list reference](https://docs.aws.amazon.com/vpc/latest/tgw/create-prefix-list-reference.html) in the *Transit Gateways Guide*.
+  For API details, see [CreateTransitGatewayPrefixListReference](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-transit-gateway-prefix-list-reference.html) in *AWS CLI Command Reference*.

## create-transit-gateway-route-table

<a name="ec2_CreateTransitGatewayRouteTable_cli_topic"></a>

The following code example shows how to use create-transit-gateway-route-table.

AWS CLI
To create a Transit Gateway Route Table
The following create-transit-gateway-route-table example creates a route table for the specified transit gateway.

```
aws ec2 create-transit-gateway-route-table \
    --transit-gateway-id {{tgw-0262a0e521EXAMPLE}}
```
Output:

```
{
    "TransitGatewayRouteTable": {
        "TransitGatewayRouteTableId": "tgw-rtb-0960981be7EXAMPLE",
        "TransitGatewayId": "tgw-0262a0e521EXAMPLE",
        "State": "pending",
        "DefaultAssociationRouteTable": false,
        "DefaultPropagationRouteTable": false,
        "CreationTime": "2019-07-10T19:01:46.000Z"
    }
}
```
For more information, see [Create a transit gateway route table](https://docs.aws.amazon.com/vpc/latest/tgw/create-tgw-route-table.html) in the *Transit Gateways Guide*.
+  For API details, see [CreateTransitGatewayRouteTable](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-transit-gateway-route-table.html) in *AWS CLI Command Reference*.

## create-transit-gateway-route

<a name="ec2_CreateTransitGatewayRoute_cli_topic"></a>

The following code example shows how to use create-transit-gateway-route.

AWS CLI
To create a transit gateway route
The following create-transit-gateway-route example creates a route, with the specified destination, for the specified route table.

```
aws ec2 create-transit-gateway-route \
    --destination-cidr-block {{10.0.2.0/24}} \
    --transit-gateway-route-table-id {{tgw-rtb-0b6f6aaa01EXAMPLE}} \
    --transit-gateway-attachment-id {{tgw-attach-0b5968d3b6EXAMPLE}}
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
        "State": "active"
    }
}
```
For more information, see [Transit gateway route tables](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-route-tables.html) in the *Transit Gateways Guide*.
+  For API details, see [CreateTransitGatewayRoute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-transit-gateway-route.html) in *AWS CLI Command Reference*.
