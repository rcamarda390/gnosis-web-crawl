---
title: "Amazon EC2 examples using AWS CLI: monitor-instances"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: monitor-instances."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-287.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-289.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: monitor-instances.

## monitor-instances

<a name="ec2_MonitorInstances_cli_topic"></a>

The following code example shows how to use monitor-instances.

AWS CLI
To enable detailed monitoring for an instance
The following monitor-instances example enables detailed monitoring for the specified instance.

```
aws ec2 monitor-instances \
    --instance-ids {{i-1234567890abcdef0}}
```
Output:

```
{
    "InstanceMonitorings": [
        {
            "InstanceId": "i-1234567890abcdef0",
            "Monitoring": {
                "State": "pending"
            }
        }
    ]
}
```
For more information, see [Manage detailed monitoring for your EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/manage-detailed-monitoring.html) in the *Amazon EC2 User Guide*.
+  For API details, see [MonitorInstances](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/monitor-instances.html) in *AWS CLI Command Reference*.

## move-address-to-vpc

<a name="ec2_MoveAddressToVpc_cli_topic"></a>

The following code example shows how to use move-address-to-vpc.

AWS CLI
To move an address to EC2-VPC
The following move-address-to-vpc example moves Elastic IP address 54.123.4.56 to the EC2-VPC platform.

```
aws ec2 move-address-to-vpc \
    --public-ip {{54.123.4.56}}
```
Output:

```
{
    "Status": "MoveInProgress"
}
```
For more information, see [Elastic IP addresses](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html) in the *Amazon EC2 User Guide*.
+  For API details, see [MoveAddressToVpc](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/move-address-to-vpc.html) in *AWS CLI Command Reference*.

## move-byoip-cidr-to-ipam

<a name="ec2_MoveByoipCidrToIpam_cli_topic"></a>

The following code example shows how to use move-byoip-cidr-to-ipam.

AWS CLI
To transfer a BYOIP CIDR to IPAM
The following move-byoip-cidr-to-ipam example transfers a BYOIP CIDR to IPAM.
For Linux, use the following command.

```
aws ec2 move-byoip-cidr-to-ipam \
    --ipam-pool-id {{ipam-pool-0a03d430ca3f5c035}} \
    --ipam-pool-owner {{123456789012}} \
    --cidr {{130.137.249.0/24}}
```
For Windows, use the following command.

```
aws ec2 move-byoip-cidr-to-ipam {{^}}
    --ipam-pool-id {{ipam-pool-0a03d430ca3f5c035}} {{^}}
    --ipam-pool-owner {{123456789012}} {{^}}
    --cidr {{130.137.249.0/24}}
```
Output:

```
{
    "ByoipCidr": {
        "Cidr": "130.137.249.0/24",
        "State": "pending-transfer"
    }
}
```
For more information, see [Tutorial: Transfer an existing BYOIP IPv4 CIDR to IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/tutorials-byoip-ipam-transfer-ipv4.html) in the *Amazon VPC IPAM User Guide*.
+  For API details, see [MoveByoipCidrToIpam](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/move-byoip-cidr-to-ipam.html) in *AWS CLI Command Reference*.

## provision-byoip-cidr

<a name="ec2_ProvisionByoipCidr_cli_topic"></a>

The following code example shows how to use provision-byoip-cidr.

AWS CLI
To provision an address range
The following provision-byoip-cidr example provisions a public IP address range for use with AWS.

```
aws ec2 provision-byoip-cidr \
    --cidr {{203.0.113.25/24}} \
    --cidr-authorization-context Message="$text_message",Signature="$signed_message"
```
Output:

```
{
    "ByoipCidr": {
        "Cidr": "203.0.113.25/24",
        "State": "pending-provision"
    }
}
```
For more information about creating the messages strings for the authorization context, see [Bring Your Own IP Addresses](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-byoip.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ProvisionByoipCidr](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/provision-byoip-cidr.html) in *AWS CLI Command Reference*.
