---
title: "Amazon EC2 examples using AWS CLI: delete-vpn-connection"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: delete-vpn-connection."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-97.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-99.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: delete-vpn-connection.

## delete-vpn-connection

<a name="ec2_DeleteVpnConnection_cli_topic"></a>

The following code example shows how to use delete-vpn-connection.

AWS CLI
To delete a VPN connection
The following delete-vpn-connection example deletes the specified VPN connection.

```
aws ec2 delete-vpn-connection \
    --vpn-connection-id {{vpn-40f41529}}
```
This command produces no output.
For more information, see [Delete an AWS Site-to-Site VPN connection](https://docs.aws.amazon.com/vpn/latest/s2svpn/delete-vpn-connection.html) in the *AWS Site-to-Site VPN User Guide*.
+  For API details, see [DeleteVpnConnection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-vpn-connection.html) in *AWS CLI Command Reference*.

## delete-vpn-gateway

<a name="ec2_DeleteVpnGateway_cli_topic"></a>

The following code example shows how to use delete-vpn-gateway.

AWS CLI
To delete a virtual private gateway
The following delete-vpn-gateway example deletes the specified virtual private gateway.

```
aws ec2 delete-vpn-gateway \
    --vpn-gateway-id {{vgw-9a4cacf3}}
```
This command produces no output.
For more information, see [Detach and delete a virtual private gateway in AWS Site-to-Site VPN](https://docs.aws.amazon.com/vpn/latest/s2svpn/delete-vgw.html) in the *AWS Site-to-Site VPN User Guide*.
+  For API details, see [DeleteVpnGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-vpn-gateway.html) in *AWS CLI Command Reference*.

## deprovision-byoip-cidr

<a name="ec2_DeprovisionByoipCidr_cli_topic"></a>

The following code example shows how to use deprovision-byoip-cidr.

AWS CLI
To remove an IP address range from use
The following deprovision-byoip-cidr example removes the specified address range from use with AWS.

```
aws ec2 deprovision-byoip-cidr \
    --cidr {{203.0.113.25/24}}
```
Output:

```
{
    "ByoipCidr": {
        "Cidr": "203.0.113.25/24",
        "State": "pending-deprovision"
    }
}
```
For more information, see [Bring your own IP addresses (BYOIP) to Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-byoip.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DeprovisionByoipCidr](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/deprovision-byoip-cidr.html) in *AWS CLI Command Reference*.

## deprovision-ipam-pool-cidr

<a name="ec2_DeprovisionIpamPoolCidr_cli_topic"></a>

The following code example shows how to use deprovision-ipam-pool-cidr.

AWS CLI
To deprovision an IPAM pool CIDR
The following deprovision-ipam-pool-cidr example deprovisions a CIDR provisioned to an IPAM pool.
The following command is for Linux.

```
aws ec2 deprovision-ipam-pool-cidr \
    --ipam-pool-id {{ipam-pool-02ec043a19bbe5d08}} \
    --cidr {{11.0.0.0/16}}
```
The following command is for Windows.

```
aws ec2 deprovision-ipam-pool-cidr {{^}}
    --ipam-pool-id {{ipam-pool-02ec043a19bbe5d08}} {{^}}
    --cidr {{11.0.0.0/16}}
```
Output:

```
{
    "IpamPoolCidr": {
        "Cidr": "11.0.0.0/16",
        "State": "pending-deprovision"
    }
}
```
For more information, see [Deprovision pool CIDRs](https://docs.aws.amazon.com/vpc/latest/ipam/depro-pool-cidr-ipam.html) in the *Amazon VPC IPAM User Guide*.
+  For API details, see [DeprovisionIpamPoolCidr](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/deprovision-ipam-pool-cidr.html) in *AWS CLI Command Reference*.

## deregister-image

<a name="ec2_DeregisterImage_cli_topic"></a>

The following code example shows how to use deregister-image.

AWS CLI
To deregister an AMI
The following deregister-image example deregisters the specified AMI.

```
aws ec2 deregister-image \
    --image-id {{ami-4fa54026}}
```
Output:

```
{
    "Return": true
}
```
For more information, see [Deregister an Amazon EC2 AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/deregister-ami.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DeregisterImage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/deregister-image.html) in *AWS CLI Command Reference*.
