---
title: "Amazon EC2 examples using AWS CLI: attach-volume"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: attach-volume."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-16.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: attach-volume.

## attach-volume

<a name="ec2_AttachVolume_cli_topic"></a>

The following code example shows how to use attach-volume.

AWS CLI
To attach a volume to an instance
The following attach-volume example attaches a volume (vol-1234567890abcdef0) to an instance (i-01474ef662b89480) as /dev/sdf.

```
aws ec2 attach-volume \
    --volume-id {{vol-1234567890abcdef0}} \
    --instance-id {{i-01474ef662b89480}} \
    --device {{/dev/sdf}}
```
Output:

```
{
    "AttachTime": "2024-03-10T21:47:12.000Z",
    "InstanceId": "i-01474ef662b89480",
    "VolumeId": "vol-1234567890abcdef0",
    "State": "attaching",
    "Device": "/dev/sdf"
}
```
For more information, see [Attach an Amazon EBS volume to an Amazon EC2 instance](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-attaching-volume.html) in the *Amazon EBS User Guide*.
+  For API details, see [AttachVolume](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/attach-volume.html) in *AWS CLI Command Reference*.

## attach-vpn-gateway

<a name="ec2_AttachVpnGateway_cli_topic"></a>

The following code example shows how to use attach-vpn-gateway.

AWS CLI
To attach a virtual private gateway to your VPC
The following attach-vpn-gateway example attaches the specified virtual private gateway to the specified VPC.

```
aws ec2 attach-vpn-gateway \
    --vpn-gateway-id {{vgw-9a4cacf3}} \
    --vpc-id {{vpc-a01106c2}}
```
Output:

```
{
    "VpcAttachment": {
        "State": "attaching",
        "VpcId": "vpc-a01106c2"
    }
}
```
For more information, see [Get started with AWS Site-to-Site VPN](https://docs.aws.amazon.com/vpn/latest/s2svpn/SetUpVPNConnections.html) in the *AWS Site-to-Site VPN User Guide*.
+  For API details, see [AttachVpnGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/attach-vpn-gateway.html) in *AWS CLI Command Reference*.

## authorize-client-vpn-ingress

<a name="ec2_AuthorizeClientVpnIngress_cli_topic"></a>

The following code example shows how to use authorize-client-vpn-ingress.

AWS CLI
To add an authorization rule for a Client VPN endpoint
The following authorize-client-vpn-ingress example adds an ingress authorization rule that permits all clients to access the internet (0.0.0.0/0).

```
aws ec2 authorize-client-vpn-ingress \
    --client-vpn-endpoint-id {{cvpn-endpoint-123456789012abcde}} \
    --target-network-cidr {{0.0.0.0/0}} \
    --authorize-all-groups
```
Output:

```
{
    "Status": {
        "Code": "authorizing"
    }
}
```
For more information, see [Authorization Rules](https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/cvpn-working-rules.html) in the *AWS Client VPN Administrator Guide*.
+  For API details, see [AuthorizeClientVpnIngress](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/authorize-client-vpn-ingress.html) in *AWS CLI Command Reference*.
