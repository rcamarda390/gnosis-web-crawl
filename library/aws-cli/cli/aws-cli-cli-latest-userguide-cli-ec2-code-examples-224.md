---
title: "Amazon EC2 examples using AWS CLI: disassociate-nat-gateway-address"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: disassociate-nat-gateway-address."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-223.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-225.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: disassociate-nat-gateway-address.

## disassociate-nat-gateway-address

<a name="ec2_DisassociateNatGatewayAddress_cli_topic"></a>

The following code example shows how to use disassociate-nat-gateway-address.

AWS CLI
To disassociate an Elastic IP address from a public NAT gateway
The following disassociate-nat-gateway-address example disassociates the specified Elastic IP address from the specified public NAT gateway.

```
aws ec2 disassociate-nat-gateway-address \
    --nat-gateway-id {{nat-1234567890abcdef0}} \
    --association-ids {{eipassoc-0f96bdca17EXAMPLE}}
```
Output:

```
{
    "NatGatewayId": "nat-1234567890abcdef0",
    "NatGatewayAddresses": [
        {
            "AllocationId": "eipalloc-0be6ecac95EXAMPLE",
            "NetworkInterfaceId": "eni-09cc4b2558794f7f9",
            "PrivateIp": "10.0.0.74",
            "PublicIp": "3.211.231.218",
            "AssociationId": "eipassoc-0f96bdca17EXAMPLE",
            "IsPrimary": false,
            "Status": "disassociating"
        }
    ]
}
```
For more information, see [NAT gateways](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html) in the *Amazon VPC User Guide*.
+  For API details, see [DisassociateNatGatewayAddress](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disassociate-nat-gateway-address.html) in *AWS CLI Command Reference*.

## disassociate-route-table

<a name="ec2_DisassociateRouteTable_cli_topic"></a>

The following code example shows how to use disassociate-route-table.

AWS CLI
To disassociate a route table
The following disassociate-route-table example disassociates the specified route table from the specified subnet.

```
aws ec2 disassociate-route-table \
    --association-id {{rtbassoc-781d0d1a}}
```
This command produces no output.
For more information, see [Change the route table for a subnet](https://docs.aws.amazon.com/vpc/latest/userguide/WorkWithRouteTables.html#ChangeRouteTable) in the *Amazon VPC User Guide*.
+  For API details, see [DisassociateRouteTable](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disassociate-route-table.html) in *AWS CLI Command Reference*.

## disassociate-security-group-vpc

<a name="ec2_DisassociateSecurityGroupVpc_cli_topic"></a>

The following code example shows how to use disassociate-security-group-vpc.

AWS CLI
To disassociate a security group from a VPC
The following disassociate-security-group-vpc example disassociates the specified security group from the specified VPC.

```
aws ec2 disassociate-security-group-vpc \
    --group-id {{sg-04dbb43907d3f8a78}} \
    --vpc-id {{vpc-0bf4c2739bc05a694}}
```
Output:

```
{
    "State": "disassociating"
}
```
For more information, see [Associate security groups with multiple VPCs](https://docs.aws.amazon.com/vpc/latest/userguide/security-group-assoc.html) in the *Amazon VPC User Guide*.
+  For API details, see [DisassociateSecurityGroupVpc](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disassociate-security-group-vpc.html) in *AWS CLI Command Reference*.

## disassociate-subnet-cidr-block

<a name="ec2_DisassociateSubnetCidrBlock_cli_topic"></a>

The following code example shows how to use disassociate-subnet-cidr-block.

AWS CLI
To disassociate an IPv6 CIDR block from a subnet
The following disassociate-subnet-cidr-block example disassociates an IPv6 CIDR block from a subnet using the association ID for the CIDR block.

```
aws ec2 disassociate-subnet-cidr-block \
    --association-id {{subnet-cidr-assoc-3aa54053}}
```
Output:

```
{
    "SubnetId": "subnet-5f46ec3b",
    "Ipv6CidrBlockAssociation": {
        "Ipv6CidrBlock": "2001:db8:1234:1a00::/64",
        "AssociationId": "subnet-cidr-assoc-3aa54053",
        "Ipv6CidrBlockState": {
            "State": "disassociating"
        }
    }
}
```
For more information, see [Add or remove an IPv6 CIDR block from your subnet](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-associate-ipv6-cidr.html) in the *Amazon VPC User Guide*.
+  For API details, see [DisassociateSubnetCidrBlock](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disassociate-subnet-cidr-block.html) in *AWS CLI Command Reference*.
