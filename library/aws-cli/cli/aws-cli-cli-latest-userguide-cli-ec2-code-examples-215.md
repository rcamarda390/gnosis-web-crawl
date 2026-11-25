---
title: "Amazon EC2 examples using AWS CLI: describe-vpn-gateways"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-vpn-gateways."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-214.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-216.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-vpn-gateways.

## describe-vpn-gateways

<a name="ec2_DescribeVpnGateways_cli_topic"></a>

The following code example shows how to use describe-vpn-gateways.

AWS CLI
To describe your virtual private gateways
The following describe-vpn-gateways example describes your virtual private gateways.

```
aws ec2 describe-vpn-gateways
```
Output:

```
{
    "VpnGateways": [
        {
            "State": "available",
            "Type": "ipsec.1",
            "VpnGatewayId": "vgw-f211f09b",
            "VpcAttachments": [
                {
                    "State": "attached",
                    "VpcId": "vpc-98eb5ef5"
                }
            ]
        },
        {
            "State": "available",
            "Type": "ipsec.1",
            "VpnGatewayId": "vgw-9a4cacf3",
            "VpcAttachments": [
                {
                    "State": "attaching",
                    "VpcId": "vpc-a01106c2"
                }
            ]
        }
    ]
}
```
For more information, see [How AWS Site-to-Site VPN works](https://docs.aws.amazon.com/vpn/latest/s2svpn/how_it_works.html) in the *AWS Site-to-Site VPN User Guide*.
+  For API details, see [DescribeVpnGateways](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-vpn-gateways.html) in *AWS CLI Command Reference*.

## detach-classic-link-vpc

<a name="ec2_DetachClassicLinkVpc_cli_topic"></a>

The following code example shows how to use detach-classic-link-vpc.

AWS CLI
To unlink (detach) an EC2-Classic instance from a VPC
The following detach-classic-link-vpc example unlinks instance i-0598c7d356eba48d7 from VPC vpc-88888888.

```
aws ec2 detach-classic-link-vpc \
    --instance-id {{i-0598c7d356eba48d7}} \
    --vpc-id {{vpc-88888888}}
```
Output:

```
{
    "Return": true
}
```
+  For API details, see [DetachClassicLinkVpc](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/detach-classic-link-vpc.html) in *AWS CLI Command Reference*.

## detach-internet-gateway

<a name="ec2_DetachInternetGateway_cli_topic"></a>

The following code example shows how to use detach-internet-gateway.

AWS CLI
To detach an internet gateway from your VPC
The following detach-internet-gateway example detaches the specified internet gateway from the specific VPC.

```
aws ec2 detach-internet-gateway \
    --internet-gateway-id {{igw-0d0fb496b3EXAMPLE}} \
    --vpc-id {{vpc-0a60eb65b4EXAMPLE}}
```
This command produces no output.
For more information, see [Internet gateways](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Internet_Gateway.html) in the *Amazon VPC User Guide*.
+  For API details, see [DetachInternetGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/detach-internet-gateway.html) in *AWS CLI Command Reference*.

## detach-network-interface

<a name="ec2_DetachNetworkInterface_cli_topic"></a>

The following code example shows how to use detach-network-interface.

AWS CLI
To detach a network interface from your instance
The following detach-network-interface example detaches the specified network interface from the specified instance.

```
aws ec2 detach-network-interface \
    --attachment-id {{eni-attach-66c4350a}}
```
This command produces no output.
For more information, see [Elastic network interfaces](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-eni.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DetachNetworkInterface](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/detach-network-interface.html) in *AWS CLI Command Reference*.
