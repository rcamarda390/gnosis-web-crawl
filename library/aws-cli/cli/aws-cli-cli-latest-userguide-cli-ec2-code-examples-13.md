---
title: "Amazon EC2 examples using AWS CLI: associate-vpc-cidr-block"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: associate-vpc-cidr-block."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-14.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: associate-vpc-cidr-block.

## associate-vpc-cidr-block

<a name="ec2_AssociateVpcCidrBlock_cli_topic"></a>

The following code example shows how to use associate-vpc-cidr-block.

AWS CLI
Example 1: To associate an Amazon-provided IPv6 CIDR block with a VPC
The following associate-vpc-cidr-block example associates an IPv6 CIDR block with the specified VPC.

```
aws ec2 associate-vpc-cidr-block \
    --amazon-provided-ipv6-cidr-block \
    --ipv6-cidr-block-network-border-group {{us-west-2-lax-1}}  \
    --vpc-id {{vpc-8EXAMPLE}}
```
Output:

```
{
    "Ipv6CidrBlockAssociation": {
        "AssociationId": "vpc-cidr-assoc-0838ce7d9dEXAMPLE",
        "Ipv6CidrBlockState": {
            "State": "associating"
        },
        "NetworkBorderGroup": "us-west-2-lax-1"
    },
    "VpcId": "vpc-8EXAMPLE"
}
```
For more information, see [Add or remove a CIDR block from your VPC](https://docs.aws.amazon.com/vpc/latest/userguide/add-ipv4-cidr.html) in the *Amazon VPC User Guide*.
Example 2: To associate an additional IPv4 CIDR block with a VPC
The following associate-vpc-cidr-block example associates the IPv4 CIDR block 10.2.0.0/16 with the specified VPC.

```
aws ec2 associate-vpc-cidr-block \
    --vpc-id {{vpc-1EXAMPLE}} \
    --cidr-block {{10.2.0.0/16}}
```
Output:

```
{
    "CidrBlockAssociation": {
        "AssociationId": "vpc-cidr-assoc-2EXAMPLE",
        "CidrBlock": "10.2.0.0/16",
        "CidrBlockState": {
            "State": "associating"
        }
    },
    "VpcId": "vpc-1EXAMPLE"
}
```
For more information, see [Add or remove a CIDR block from your VPC](https://docs.aws.amazon.com/vpc/latest/userguide/add-ipv4-cidr.html) in the *Amazon VPC User Guide*.
+  For API details, see [AssociateVpcCidrBlock](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/associate-vpc-cidr-block.html) in *AWS CLI Command Reference*.

## attach-classic-link-vpc

<a name="ec2_AttachClassicLinkVpc_cli_topic"></a>

The following code example shows how to use attach-classic-link-vpc.

AWS CLI
To link (attach) an EC2-Classic instance to a VPC
The following attach-classic-link-vpc example links instance i-1234567890abcdef0 to VPC vpc-88888888 through the VPC security group sg-12312312.

```
aws ec2 attach-classic-link-vpc \
    --instance-id {{i-1234567890abcdef0}} \
    --vpc-id {{vpc-88888888}} \
    --groups {{sg-12312312}}
```
Output:

```
{
    "Return": true
}
```
+  For API details, see [AttachClassicLinkVpc](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/attach-classic-link-vpc.html) in *AWS CLI Command Reference*.

## attach-internet-gateway

<a name="ec2_AttachInternetGateway_cli_topic"></a>

The following code example shows how to use attach-internet-gateway.

AWS CLI
To attach an internet gateway to your VPC
The following attach-internet-gateway example attaches the specified internet gateway to the specific VPC.

```
aws ec2 attach-internet-gateway \
    --internet-gateway-id {{igw-0d0fb496b3EXAMPLE}} \
    --vpc-id {{vpc-0a60eb65b4EXAMPLE}}
```
This command produces no output.
For more information, see [Internet gateways](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Internet_Gateway.html) in the *Amazon VPC User Guide*.
+  For API details, see [AttachInternetGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/attach-internet-gateway.html) in *AWS CLI Command Reference*.
