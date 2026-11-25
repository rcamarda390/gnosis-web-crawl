---
title: "Amazon EC2 examples using AWS CLI: disassociate-transit-gateway-multicast-domain"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: disassociate-transit-gateway-multicast-domain."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-224.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-226.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: disassociate-transit-gateway-multicast-domain.

## disassociate-transit-gateway-multicast-domain

<a name="ec2_DisassociateTransitGatewayMulticastDomain_cli_topic"></a>

The following code example shows how to use disassociate-transit-gateway-multicast-domain.

AWS CLI
To disassociate subnets from a multicast domain
The following disassociate-transit-gateway-multicast-domain example disassociates a subnet from the specified multicast domain.

```
aws ec2 disassociate-transit-gateway-multicast-domain \
    --transit-gateway-attachment-id {{tgw-attach-070e571cd1EXAMPLE}} \
    --subnet-ids {{subnet-000de86e3bEXAMPLE}} \
    --transit-gateway-multicast-domain-id {{tgw-mcast-domain-0c4905cef7EXAMPLE}}
```
Output:

```
{
    "Associations": {
        "TransitGatewayMulticastDomainId": "tgw-mcast-domain-0c4905cef7EXAMPLE",
        "TransitGatewayAttachmentId": "tgw-attach-070e571cd1EXAMPLE",
        "ResourceId": "vpc-7EXAMPLE",
        "ResourceType": "vpc",
        "Subnets": [
            {
                "SubnetId": "subnet-000de86e3bEXAMPLE",
                "State": "disassociating"
            }
        ]
    }
}
```
For more information, see [Multicast domains](https://docs.aws.amazon.com/vpc/latest/tgw/multicast-domains-about.html) in the *Transit Gateways Guide*.
+  For API details, see [DisassociateTransitGatewayMulticastDomain](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disassociate-transit-gateway-multicast-domain.html) in *AWS CLI Command Reference*.

## disassociate-transit-gateway-route-table

<a name="ec2_DisassociateTransitGatewayRouteTable_cli_topic"></a>

The following code example shows how to use disassociate-transit-gateway-route-table.

AWS CLI
To disassociate a transit gateway route table from a resource attachment
The following disassociate-transit-gateway-route-table example disassociates the specified attachment from the transit gateway route table.

```
aws ec2 disassociate-transit-gateway-route-table \
    --transit-gateway-route-table-id {{tgw-rtb-002573ed1eEXAMPLE}} \
    --transit-gateway-attachment-id {{tgw-attach-08e0bc912cEXAMPLE}}
```
Output:

```
{
    "Association": {
        "TransitGatewayRouteTableId": "tgw-rtb-002573ed1eEXAMPLE",
        "TransitGatewayAttachmentId": "tgw-attach-08e0bc912cEXAMPLE",
        "ResourceId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "ResourceType": "direct-connect-gateway",
        "State": "disassociating"
    }
}
```
For more information, see [Transit gateway route tables](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-route-tables.html) in the *Transit Gateways Guide*.
+  For API details, see [DisassociateTransitGatewayRouteTable](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disassociate-transit-gateway-route-table.html) in *AWS CLI Command Reference*.
