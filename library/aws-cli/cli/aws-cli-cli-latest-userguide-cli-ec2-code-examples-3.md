---
title: "Amazon EC2 examples using AWS CLI: accept-vpc-peering-connection"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: accept-vpc-peering-connection."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-4.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: accept-vpc-peering-connection.

## accept-vpc-peering-connection

<a name="ec2_AcceptVpcPeeringConnection_cli_topic"></a>

The following code example shows how to use accept-vpc-peering-connection.

AWS CLI
To accept a VPC peering connection
The following accept-vpc-peering-connection example accepts the specified VPC peering connection request.

```
aws ec2 accept-vpc-peering-connection \
    --vpc-peering-connection-id {{pcx-1a2b3c4d}}
```
Output:

```
{
    "VpcPeeringConnection": {
        "Status": {
            "Message": "Provisioning",
            "Code": "provisioning"
        },
        "Tags": [],
        "AccepterVpcInfo": {
            "OwnerId": "123456789012",
            "VpcId": "vpc-44455566",
            "CidrBlock": "10.0.1.0/28"
        },
        "VpcPeeringConnectionId": "pcx-1a2b3c4d",
        "RequesterVpcInfo": {
            "OwnerId": "123456789012",
            "VpcId": "vpc-111abc45",
            "CidrBlock": "10.0.0.0/28"
        }
    }
}
```
For more information, see [Accept or reject a VPC peering connection](https://docs.aws.amazon.com/vpc/latest/peering/accept-vpc-peering-connection.html) in the *Amazon VPC Peering Guide*.
+  For API details, see [AcceptVpcPeeringConnection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/accept-vpc-peering-connection.html) in *AWS CLI Command Reference*.

## advertise-byoip-cidr

<a name="ec2_AdvertiseByoipCidr_cli_topic"></a>

The following code example shows how to use advertise-byoip-cidr.

AWS CLI
To advertise an address range
The following advertise-byoip-cidr example advertises the specified public IPv4 address range.

```
aws ec2 advertise-byoip-cidr \
    --cidr {{203.0.113.25/24}}
```
Output:

```
{
    "ByoipCidr": {
        "Cidr": "203.0.113.25/24",
        "StatusMessage": "ipv4pool-ec2-1234567890abcdef0",
        "State": "provisioned"
    }
}
```
For more information, see [Bring your own IP addresses (BYOIP) to Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-byoip.html) in the *Amazon EC2 User Guide*.
+  For API details, see [AdvertiseByoipCidr](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/advertise-byoip-cidr.html) in *AWS CLI Command Reference*.

## allocate-address

<a name="ec2_AllocateAddress_cli_topic"></a>

The following code example shows how to use allocate-address.

AWS CLI
Example 1: To allocate an Elastic IP address from Amazon's address pool
The following allocate-address example allocates an Elastic IP address. Amazon EC2 selects the address from Amazon's address pool.

```
aws ec2 allocate-address
```
Output:

```
{
    "PublicIp": "70.224.234.241",
    "AllocationId": "eipalloc-01435ba59eEXAMPLE",
    "PublicIpv4Pool": "amazon",
    "NetworkBorderGroup": "us-west-2",
    "Domain": "vpc"
}
```
For more information, see [Elastic IP addresses](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html) in the *Amazon EC2 User Guide*.
Example 2: To allocate an Elastic IP address and associate it with a network border group
The following allocate-address example allocates an Elastic IP address and associates it with the specified network border group.

```
aws ec2 allocate-address \
    --network-border-group {{us-west-2-lax-1}}
```
Output:

```
{
    "PublicIp": "70.224.234.241",
    "AllocationId": "eipalloc-e03dd489ceEXAMPLE",
    "PublicIpv4Pool": "amazon",
    "NetworkBorderGroup": "us-west-2-lax-1",
    "Domain": "vpc"
}
```
For more information, see [Elastic IP addresses](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html) in the *Amazon EC2 User Guide*.
Example 3: To allocate an Elastic IP address from an address pool that you own
The following allocate-address example allocates an Elastic IP address from an address pool that you have brought to your Amazon Web Services account. Amazon EC2 selects the address from the address pool.

```
aws ec2 allocate-address \
    --public-ipv4-pool {{ipv4pool-ec2-1234567890abcdef0}}
```
Output:
