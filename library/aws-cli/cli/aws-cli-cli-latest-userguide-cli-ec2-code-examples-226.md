---
title: "Amazon EC2 examples using AWS CLI: disassociate-vpc-cidr-block"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: disassociate-vpc-cidr-block."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-225.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-227.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: disassociate-vpc-cidr-block.

## disassociate-vpc-cidr-block

<a name="ec2_DisassociateVpcCidrBlock_cli_topic"></a>

The following code example shows how to use disassociate-vpc-cidr-block.

AWS CLI
Example 1: To disassociate an IPv6 CIDR block from a VPC
The following disassociate-vpc-cidr-block example disassociates an IPv6 CIDR block from a VPC using the association ID for the CIDR block.

```
aws ec2 disassociate-vpc-cidr-block \
    --association-id {{vpc-cidr-assoc-eca54085}}
```
Output:

```
{
    "Ipv6CidrBlockAssociation": {
        "Ipv6CidrBlock": "2001:db8:1234:1a00::/56",
        "AssociationId": "vpc-cidr-assoc-eca54085",
        "Ipv6CidrBlockState": {
            "State": "disassociating"
        }
    },
    "VpcId": "vpc-a034d6c4"
}
```
For more information, see [Add or remove a CIDR block from your VPC](https://docs.aws.amazon.com/vpc/latest/userguide/add-ipv4-cidr.html) in the *Amazon VPC User Guide*.
Example 2: To disassociate an IPv4 CIDR block from a VPC
The following disassociate-vpc-cidr-block example disassociates an IPv4 CIDR block from a VPC.

```
aws ec2 disassociate-vpc-cidr-block \
    --association-id {{vpc-cidr-assoc-0287ac6b}}
```
Output:

```
{
    "CidrBlockAssociation": {
        "AssociationId": "vpc-cidr-assoc-0287ac6b",
        "CidrBlock": "172.18.0.0/16",
        "CidrBlockState": {
            "State": "disassociating"
        }
    },
    "VpcId": "vpc-27621243"
}
```
For more information, see [Add or remove a CIDR block from your VPC](https://docs.aws.amazon.com/vpc/latest/userguide/add-ipv4-cidr.html) in the *Amazon VPC User Guide*.
+  For API details, see [DisassociateVpcCidrBlock](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disassociate-vpc-cidr-block.html) in *AWS CLI Command Reference*.

## enable-address-transfer

<a name="ec2_EnableAddressTransfer_cli_topic"></a>

The following code example shows how to use enable-address-transfer.

AWS CLI
To enable an Elastic IP address transfer
The following enable-address-transfer example enables Elastic IP address transfer for the specified Elastic IP address to the specified account.

```
aws ec2 enable-address-transfer \
    --allocation-id {{eipalloc-09ad461b0d03f6aaf}} \
    --transfer-account-id {{123456789012}}
```
Output:

```
{
    "AddressTransfer": {
        "PublicIp": "100.21.184.216",
        "AllocationId": "eipalloc-09ad461b0d03f6aaf",
        "TransferAccountId": "123456789012",
        "TransferOfferExpirationTimestamp": "2023-02-22T20:51:01.000Z",
        "AddressTransferStatus": "pending"
    }
}
```
For more information, see [Transfer Elastic IP addresses](https://docs.aws.amazon.com/vpc/latest/userguide/WorkWithEIPs.html#transfer-EIPs-intro) in the *Amazon VPC User Guide*.
+  For API details, see [EnableAddressTransfer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/enable-address-transfer.html) in *AWS CLI Command Reference*.

## enable-aws-network-performance-metric-subscription

<a name="ec2_EnableAwsNetworkPerformanceMetricSubscription_cli_topic"></a>

The following code example shows how to use enable-aws-network-performance-metric-subscription.

AWS CLI
To enable a metric subscription
The following enable-aws-network-performance-metric-subscription example enables the monitoring of aggregate network latency between the specified source and destination Regions.

```
aws ec2 enable-aws-network-performance-metric-subscription \
    --source {{us-east-1}} \
    --destination {{eu-west-1}} \
    --metric {{aggregate-latency}} \
    --statistic {{p50}}
```
Output:

```
{
    "Output": true
}
```
For more information, see [Manage subscriptions](https://docs.aws.amazon.com/network-manager/latest/infrastructure-performance/nmip-subscriptions-cw.html) in the *Infrastructure Performance User Guide*.
+  For API details, see [EnableAwsNetworkPerformanceMetricSubscription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/enable-aws-network-performance-metric-subscription.html) in *AWS CLI Command Reference*.
