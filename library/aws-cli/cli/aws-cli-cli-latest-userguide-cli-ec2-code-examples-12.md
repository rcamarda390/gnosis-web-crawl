---
title: "Amazon EC2 examples using AWS CLI: associate-transit-gateway-multicast-domain"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: associate-transit-gateway-multicast-domain."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-13.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: associate-transit-gateway-multicast-domain.

## associate-transit-gateway-multicast-domain

<a name="ec2_AssociateTransitGatewayMulticastDomain_cli_topic"></a>

The following code example shows how to use associate-transit-gateway-multicast-domain.

AWS CLI
To associate a transit gateway with a multicast domain
The following associate-transit-gateway-multicast-domain example associates the specified subnet and attachment with the specified multicast domain.

```
aws ec2 associate-transit-gateway-multicast-domain \
    --transit-gateway-multicast-domain-id {{tgw-mcast-domain-0c4905cef79d6e597}} \
    --transit-gateway-attachment-id {{tgw-attach-028c1dd0f8f5cbe8e}} \
    --subnet-ids {{subnet-000de86e3b49c932a}} \
    --transit-gateway-multicast-domain-id {{tgw-mcast-domain-0c4905cef7EXAMPLE}}
```
Output:

```
{
    "Associations": {
        "TransitGatewayMulticastDomainId": "tgw-mcast-domain-0c4905cef79d6e597",
        "TransitGatewayAttachmentId": "tgw-attach-028c1dd0f8f5cbe8e",
        "ResourceId": "vpc-01128d2c240c09bd5",
        "ResourceType": "vpc",
        "Subnets": [
            {
                "SubnetId": "subnet-000de86e3b49c932a",
                "State": "associating"
            }
        ]
    }
}
```
For more information, see [Multicast domains](https://docs.aws.amazon.com/vpc/latest/tgw/multicast-domains-about.html) in the *Transit Gateways Guide*.
+  For API details, see [AssociateTransitGatewayMulticastDomain](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/associate-transit-gateway-multicast-domain.html) in *AWS CLI Command Reference*.

## associate-transit-gateway-route-table

<a name="ec2_AssociateTransitGatewayRouteTable_cli_topic"></a>

The following code example shows how to use associate-transit-gateway-route-table.

AWS CLI
To associate a transit gateway route table with a transit gateway attachment
The following associate-transit-gateway-route-table example associates the specified transit gateway route table with the specified VPC attachment.

```
aws ec2 associate-transit-gateway-route-table \
    --transit-gateway-route-table-id {{tgw-rtb-002573ed1eEXAMPLE}} \
    --transit-gateway-attachment-id {{tgw-attach-0b5968d3b6EXAMPLE}}
```
Output:

```
{
    "Association": {
        "TransitGatewayRouteTableId": "tgw-rtb-002573ed1eEXAMPLE",
        "TransitGatewayAttachmentId": "tgw-attach-0b5968d3b6EXAMPLE",
        "ResourceId": "vpc-0065acced4EXAMPLE",
        "ResourceType": "vpc",
        "State": "associating"
    }
}
```
For more information, see [Associate a Transit Gateway Route Table](https://docs.aws.amazon.com/vpc/latest/tgw/associate-tgw-route-table.html) in the *AWS Transit Gateways Guide*.
+  For API details, see [AssociateTransitGatewayRouteTable](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/associate-transit-gateway-route-table.html) in *AWS CLI Command Reference*.
