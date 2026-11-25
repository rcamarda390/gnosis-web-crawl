---
title: "Amazon EC2 examples using AWS CLI: detach-verified-access-trust-provider"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: detach-verified-access-trust-provider."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-215.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-217.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: detach-verified-access-trust-provider.

## detach-verified-access-trust-provider

<a name="ec2_DetachVerifiedAccessTrustProvider_cli_topic"></a>

The following code example shows how to use detach-verified-access-trust-provider.

AWS CLI
To detach a trust provider from an instance
The following detach-verified-access-trust-provider example detaches the specified Verified Access trust provider from the specified Verified Access instance.

```
aws ec2 detach-verified-access-trust-provider \
    --verified-access-instance-id {{vai-0ce000c0b7643abea}} \
    --verified-access-trust-provider-id {{vatp-0bb32de759a3e19e7}}
```
Output:

```
{
    "VerifiedAccessTrustProvider": {
        "VerifiedAccessTrustProviderId": "vatp-0bb32de759a3e19e7",
        "Description": "Testing Verified Access",
        "TrustProviderType": "user",
        "UserTrustProviderType": "iam-identity-center",
        "PolicyReferenceName": "idc",
        "CreationTime": "2023-08-25T19:00:38",
        "LastUpdatedTime": "2023-08-25T19:00:38"
    },
    "VerifiedAccessInstance": {
        "VerifiedAccessInstanceId": "vai-0ce000c0b7643abea",
        "Description": "Testing Verified Access",
        "VerifiedAccessTrustProviders": [],
        "CreationTime": "2023-08-25T18:27:56",
        "LastUpdatedTime": "2023-08-25T18:27:56"
    }
}
```
For more information, see [Verified Access instances](https://docs.aws.amazon.com/verified-access/latest/ug/verified-access-instances.html) in the *AWS Verified Access User Guide*.
+  For API details, see [DetachVerifiedAccessTrustProvider](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/detach-verified-access-trust-provider.html) in *AWS CLI Command Reference*.

## detach-volume

<a name="ec2_DetachVolume_cli_topic"></a>

The following code example shows how to use detach-volume.

AWS CLI
To detach a volume from an instance
The following detach-volume example detaches the volume (vol-049df61146c4d7901) from the instance it is attached to.

```
aws ec2 detach-volume \
    --volume-id {{vol-049df61146c4d7901}}
```
Output:

```
{
    "AttachTime": "2014-02-27T19:23:06.000Z",
    "InstanceId": "i-1234567890abcdef0",
    "VolumeId": "vol-049df61146c4d7901",
    "State": "detaching",
    "Device": "/dev/sdb"
}
```
For more information, see [Detach an Amazon EBS volume from an Amazon EC2 instance](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-detaching-volume.html) in the *Amazon EBS User Guide*.
+  For API details, see [DetachVolume](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/detach-volume.html) in *AWS CLI Command Reference*.

## detach-vpn-gateway

<a name="ec2_DetachVpnGateway_cli_topic"></a>

The following code example shows how to use detach-vpn-gateway.

AWS CLI
To detach a virtual private gateway from your VPC
The following detach-vpn-gateway example detaches the specified virtual private gateway from the specified VPC.

```
aws ec2 detach-vpn-gateway \
    --vpn-gateway-id {{vgw-9a4cacf3}} \
    --vpc-id {{vpc-a01106c2}}
```
This command produces no output.
For more information, see [How AWS Site-to-Site VPN works](https://docs.aws.amazon.com/vpn/latest/s2svpn/how_it_works.html) in the *AWS Site-to-Site VPN User Guide*.
+  For API details, see [DetachVpnGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/detach-vpn-gateway.html) in *AWS CLI Command Reference*.
