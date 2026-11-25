---
title: "Amazon EC2 examples using AWS CLI: create-coip-cidr"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: create-coip-cidr."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-26.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-28.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: create-coip-cidr.

## create-coip-cidr

<a name="ec2_CreateCoipCidr_cli_topic"></a>

The following code example shows how to use create-coip-cidr.

AWS CLI
To create a range of customer-owned IP (CoIP) addresses
The following create-coip-cidr example creates the specified range of CoIP addresses in the specified CoIP pool.

```
aws ec2 create-coip-cidr \
    --cidr {{15.0.0.0/24}} \
    --coip-pool-id {{ipv4pool-coip-1234567890abcdefg}}
```
Output:

```
{
    "CoipCidr": {
        "Cidr": "15.0.0.0/24",
        "CoipPoolId": "ipv4pool-coip-1234567890abcdefg",
        "LocalGatewayRouteTableId": "lgw-rtb-abcdefg1234567890"
    }
}
```
For more information, see [Customer-owned IP addresses](https://docs.aws.amazon.com/outposts/latest/userguide/routing.html#ip-addressing) in the *AWS Outposts User Guide*.
+  For API details, see [CreateCoipCidr](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-coip-cidr.html) in *AWS CLI Command Reference*.

## create-coip-pool

<a name="ec2_CreateCoipPool_cli_topic"></a>

The following code example shows how to use create-coip-pool.

AWS CLI
To create a pool of customer-owned IP (CoIP) addresses
The following create-coip-pool example creates a CoIP pool for CoIP addresses in the specified local gateway route table.

```
aws ec2 create-coip-pool \
    --local-gateway-route-table-id {{lgw-rtb-abcdefg1234567890}}
```
Output:

```
{
    "CoipPool": {
        "PoolId": "ipv4pool-coip-1234567890abcdefg",
        "LocalGatewayRouteTableId": "lgw-rtb-abcdefg1234567890",
        "PoolArn": "arn:aws:ec2:us-west-2:123456789012:coip-pool/ipv4pool-coip-1234567890abcdefg"
    }
}
```
For more information, see [Customer-owned IP addresses](https://docs.aws.amazon.com/outposts/latest/userguide/routing.html#ip-addressing) in the *AWS Outposts User Guide*.
+  For API details, see [CreateCoipPool](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-coip-pool.html) in *AWS CLI Command Reference*.

## create-customer-gateway

<a name="ec2_CreateCustomerGateway_cli_topic"></a>

The following code example shows how to use create-customer-gateway.

AWS CLI
To create a customer gateway
The following create-customer-gateway example creates a customer gateway with the specified IP address for its outside interface.

```
aws ec2 create-customer-gateway \
    --type {{ipsec.1}} \
    --public-ip {{12.1.2.3}} \
    --bgp-asn {{65534}}
```
Output:

```
{
    "CustomerGateway": {
        "CustomerGatewayId": "cgw-0e11f167",
        "IpAddress": "12.1.2.3",
        "State": "available",
        "Type": "ipsec.1",
        "BgpAsn": "65534"
    }
}
```
For more information, see [AWS Site-to-Site VPN customer gateway devices](https://docs.aws.amazon.com/vpn/latest/s2svpn/your-cgw.html) in the *AWS Site-to-Site VPN User Guide*.
+  For API details, see [CreateCustomerGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-customer-gateway.html) in *AWS CLI Command Reference*.

## create-default-subnet

<a name="ec2_CreateDefaultSubnet_cli_topic"></a>

The following code example shows how to use create-default-subnet.

AWS CLI
To create a default subnet
The following create-default-subnet example creates a default subnet in Availability Zone us-west-2a.

```
aws ec2 create-default-subnet \
    --availability-zone {{us-west-2a}}
```
Output:

```
{
    "Subnet": {
        "AvailabilityZone": "us-west-2a",
        "Tags": [],
        "AvailableIpAddressCount": 4091,
        "DefaultForAz": true,
        "Ipv6CidrBlockAssociationSet": [],
        "VpcId": "vpc-1a2b3c4d",
        "State": "available",
        "MapPublicIpOnLaunch": true,
        "SubnetId": "subnet-1122aabb",
        "CidrBlock": "172.31.32.0/20",
        "AssignIpv6AddressOnCreation": false
    }
}
```
For more information, see [Work with your default VPC and default subnets](https://docs.aws.amazon.com/vpc/latest/userguide/work-with-default-vpc.html) in the *Amazon VPC User Guide*.
+  For API details, see [CreateDefaultSubnet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-default-subnet.html) in *AWS CLI Command Reference*.
