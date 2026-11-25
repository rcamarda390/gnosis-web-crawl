---
title: "Amazon EC2 examples using AWS CLI: describe-vpc-peering-connections (cont. 3)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-vpc-peering-connections (cont. 3)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-211.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-213.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-vpc-peering-connections (cont. 3).

## describe-vpc-peering-connections (cont. 3)

```
{
    "VpcPeeringConnections": [
        {
            "Status": {
                "Message": "Active",
                "Code": "active"
            },
            "Tags": [
                {
                    "Value": "Finance",
                    "Key": "Owner"
                }
            ],
            "AccepterVpcInfo": {
                "OwnerId": "123456789222",
                "VpcId": "vpc-44dd55ee",
                "CidrBlock": "10.1.0.0/16"
            },
            "VpcPeeringConnectionId": "pcx-cdcdcdcd",
            "RequesterVpcInfo": {
                "PeeringOptions": {
                    "AllowEgressFromLocalVpcToRemoteClassicLink": false,
                    "AllowEgressFromLocalClassicLinkToRemoteVpc": false
                },
                "OwnerId": "123456789222",
                "VpcId": "vpc-123abc45",
                "CidrBlock": "192.168.0.0/16"
            }
        }
    ]
}
```
The following describe-vpc-peering-connections example describes all of the VPC peering connections you requested for the specified VPC, vpc-1a2b3c4d.

```
aws ec2 describe-vpc-peering-connections \
    --filters {{Name=requester-vpc-info.vpc-id,Values=vpc-1a2b3c4d}}
```
Output:

## describe-vpc-peering-connections (cont. 4)

```
{
    "VpcPeeringConnections": [
        {
            "Status": {
                "Message": "Active",
                "Code": "active"
            },
            "Tags": [],
            "AccepterVpcInfo": {
                "OwnerId": "123456789222",
                "VpcId": "vpc-55ee66ff",
                "CidrBlock": "172.31.0.0/16"
            },
            "VpcPeeringConnectionId": "pcx-efefefef",
            "RequesterVpcInfo": {
                "PeeringOptions": {
                    "AllowEgressFromLocalVpcToRemoteClassicLink": false,
                    "AllowEgressFromLocalClassicLinkToRemoteVpc": false
                },
                "OwnerId": "123456789111",
                "VpcId": "vpc-1a2b3c4d",
                "CidrBlock": "10.0.1.0/28"
            }
        }
    ]
}
```
For more information, see [VPC peering connections](https://docs.aws.amazon.com/vpc/latest/peering/working-with-vpc-peering.html) in the *Amazon VPC Peering Guide*.
+  For API details, see [DescribeVpcPeeringConnections](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-vpc-peering-connections.html) in *AWS CLI Command Reference*.

## describe-vpcs

<a name="ec2_DescribeVpcs_cli_topic"></a>

The following code example shows how to use describe-vpcs.

AWS CLI
Example 1: To describe all of your VPCs
The following describe-vpcs example retrieves details about your VPCs.

```
aws ec2 describe-vpcs
```
Output:
