---
title: "Amazon EC2 examples using AWS CLI: create-local-gateway-route-table-vpc-association"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: create-local-gateway-route-table-vpc-association."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-40.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-42.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: create-local-gateway-route-table-vpc-association.

## create-local-gateway-route-table-vpc-association

<a name="ec2_CreateLocalGatewayRouteTableVpcAssociation_cli_topic"></a>

The following code example shows how to use create-local-gateway-route-table-vpc-association.

AWS CLI
To associate a VPC with a route table
The following create-local-gateway-route-table-vpc-association example associates the specified VPC with the specified local gateway route table.

```
aws ec2 create-local-gateway-route-table-vpc-association \
    --local-gateway-route-table-id {{lgw-rtb-059615ef7dEXAMPLE}} \
    --vpc-id {{vpc-07ef66ac71EXAMPLE}}
```
Output:

```
{
    "LocalGatewayRouteTableVpcAssociation": {
        "LocalGatewayRouteTableVpcAssociationId": "lgw-vpc-assoc-0ee765bcc8EXAMPLE",
        "LocalGatewayRouteTableId": "lgw-rtb-059615ef7dEXAMPLE",
        "LocalGatewayId": "lgw-09b493aa7cEXAMPLE",
        "VpcId": "vpc-07ef66ac71EXAMPLE",
        "State": "associated"
    }
}
```
For more information, see [Local gateway route tables](https://docs.aws.amazon.com/outposts/latest/userguide/routing.html) in the *AWS Outposts User Guide*.
+  For API details, see [CreateLocalGatewayRouteTableVpcAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-local-gateway-route-table-vpc-association.html) in *AWS CLI Command Reference*.

## create-local-gateway-route-table

<a name="ec2_CreateLocalGatewayRouteTable_cli_topic"></a>

The following code example shows how to use create-local-gateway-route-table.

AWS CLI
To create a local gateway route table
The following create-local-gateway-route-table example creates a local gateway route table with the direct VPC routing mode.

```
aws ec2 create-local-gateway-route-table \
    --local-gateway-id {{lgw-1a2b3c4d5e6f7g8h9}} \
    --mode {{direct-vpc-routing}}
```
Output:

```
{
    "LocalGatewayRouteTable": {
        "LocalGatewayRouteTableId": "lgw-rtb-abcdefg1234567890",
        "LocalGatewayRouteTableArn": "arn:aws:ec2:us-west-2:123456789012:local-gateway-route-table/lgw-rtb-abcdefg1234567890",
        "LocalGatewayId": "lgw-1a2b3c4d5e6f7g8h9",
        "OutpostArn": "arn:aws:outposts:us-west-2:123456789012:outpost/op-021345abcdef67890",
        "OwnerId": "123456789012",
        "State": "pending",
        "Tags": [],
        "Mode": "direct-vpc-routing"
    }
}
```
For more information, see [Local gateway route tables](https://docs.aws.amazon.com/outposts/latest/userguide/routing.html) in the *AWS Outposts User Guide*.
+  For API details, see [CreateLocalGatewayRouteTable](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-local-gateway-route-table.html) in *AWS CLI Command Reference*.

## create-local-gateway-route

<a name="ec2_CreateLocalGatewayRoute_cli_topic"></a>

The following code example shows how to use create-local-gateway-route.

AWS CLI
To create a static route for a local gateway route table
The following create-local-gateway-route example creates the specified route in the specified local gateway route table.

```
aws ec2 create-local-gateway-route \
    --destination-cidr-block {{0.0.0.0/0}} \
    --local-gateway-route-table-id {{lgw-rtb-059615ef7dEXAMPLE}}
```
Output:

```
{
    "Route": {
        "DestinationCidrBlock": "0.0.0.0/0",
        "LocalGatewayVirtualInterfaceGroupId": "lgw-vif-grp-07145b276bEXAMPLE",
        "Type": "static",
        "State": "deleted",
        "LocalGatewayRouteTableId": "lgw-rtb-059615ef7dEXAMPLE"
    }
}
```
For more information, see [Local gateway route tables](https://docs.aws.amazon.com/outposts/latest/userguide/routing.html) in the *AWS Outposts User Guide*.
+  For API details, see [CreateLocalGatewayRoute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-local-gateway-route.html) in *AWS CLI Command Reference*.
