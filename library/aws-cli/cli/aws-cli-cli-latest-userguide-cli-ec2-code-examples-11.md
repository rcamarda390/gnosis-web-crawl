---
title: "Amazon EC2 examples using AWS CLI: associate-route-table"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: associate-route-table."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-12.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: associate-route-table.

## associate-route-table

<a name="ec2_AssociateRouteTable_cli_topic"></a>

The following code example shows how to use associate-route-table.

AWS CLI
To associate a route table with a subnet
The following associate-route-table example associates the specified route table with the specified subnet.

```
aws ec2 associate-route-table \
    --route-table-id {{rtb-22574640}} \
    --subnet-id {{subnet-9d4a7b6c}}
```
Output:

```
{
    "AssociationId": "rtbassoc-781d0d1a"
}
```
For more information, see [Subnet route tables](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-route-tables.html) in the *Amazon VPC User Guide*.
+  For API details, see [AssociateRouteTable](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/associate-route-table.html) in *AWS CLI Command Reference*.

## associate-security-group-vpc

<a name="ec2_AssociateSecurityGroupVpc_cli_topic"></a>

The following code example shows how to use associate-security-group-vpc.

AWS CLI
To associate a security group with another VPC
The following associate-security-group-vpc example associates the specified security group with the specified VPC.

```
aws ec2 associate-security-group-vpc \
    --group-id {{sg-04dbb43907d3f8a78}} \
    --vpc-id {{vpc-0bf4c2739bc05a694}}
```
Output:

```
{
    "State": "associating"
}
```
For more information, see [Associate security groups with multiple VPCs](https://docs.aws.amazon.com/vpc/latest/userguide/security-group-assoc.html) in the *Amazon VPC User Guide*.
+  For API details, see [AssociateSecurityGroupVpc](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/associate-security-group-vpc.html) in *AWS CLI Command Reference*.

## associate-subnet-cidr-block

<a name="ec2_AssociateSubnetCidrBlock_cli_topic"></a>

The following code example shows how to use associate-subnet-cidr-block.

AWS CLI
To associate an IPv6 CIDR block with a subnet
The following associate-subnet-cidr-block example associates an IPv6 CIDR block with the specified subnet.

```
aws ec2 associate-subnet-cidr-block \
    --subnet-id {{subnet-5f46ec3b}} \
    --ipv6-cidr-block {{2001:db8:1234:1a00::/64}}
```
Output:

```
{
    "SubnetId": "subnet-5f46ec3b",
    "Ipv6CidrBlockAssociation": {
        "Ipv6CidrBlock": "2001:db8:1234:1a00::/64",
        "AssociationId": "subnet-cidr-assoc-3aa54053",
        "Ipv6CidrBlockState": {
            "State": "associating"
        }
    }
}
```
For more information, see [Add or remove an IPv6 CIDR block from your subnet](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-associate-ipv6-cidr.html) in the *Amazon VPC User Guide*.
+  For API details, see [AssociateSubnetCidrBlock](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/associate-subnet-cidr-block.html) in *AWS CLI Command Reference*.
