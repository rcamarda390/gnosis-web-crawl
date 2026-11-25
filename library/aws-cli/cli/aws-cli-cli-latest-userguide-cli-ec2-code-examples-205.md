---
title: "Amazon EC2 examples using AWS CLI: describe-volumes (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-volumes (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-204.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-206.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-volumes (cont. 2).

## describe-volumes (cont. 2)

```
{
    "Volumes": [
        {
            "AvailabilityZone": "us-west-2a",
            "Attachments": [],
            "Encrypted": false,
            "VolumeType": "gp2",
            "VolumeId": "vol-1234567890abcdef0",
            "State": "available",
            "Iops": 300,
            "SnapshotId": "",
            "CreateTime": "2020-02-27T00:02:41.791Z",
            "Size": 100
        }
    ]
}
```
Example 4: To describe volumes based on tags
The following describe-volumes example describes all volumes that have the tag key Name and a value that begins with Test. The output is then filtered with a query that displays only the tags and IDs of the volumes.

```
aws ec2 describe-volumes \
    --filters {{Name=tag:Name,Values=Test*}} \
    --query {{"Volumes[*].{ID:VolumeId,Tag:Tags}"}}
```
Output:

```
[
    {
        "Tag": [
            {
                "Value": "Test2",
                "Key": "Name"
            }
        ],
        "ID": "vol-1234567890abcdef0"
    },
    {
        "Tag": [
            {
                "Value": "Test1",
                "Key": "Name"
            }
        ],
        "ID": "vol-049df61146c4d7901"
    }
]
```
For additional examples using tag filters, see [Working with tags](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DescribeVolumes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-volumes.html) in *AWS CLI Command Reference*.

## describe-vpc-attribute

<a name="ec2_DescribeVpcAttribute_cli_topic"></a>

The following code example shows how to use describe-vpc-attribute.

AWS CLI
Example 1: To describe the enableDnsSupport attribute
The following describe-vpc-attribute example describes the enableDnsSupport attribute. This attribute indicates whether DNS resolution is enabled for the VPC. If this attribute is true, the Amazon DNS server resolves DNS hostnames for your instances to their corresponding IP addresses; otherwise, it does not.

```
aws ec2 describe-vpc-attribute \
    --vpc-id {{vpc-a01106c2}} \
    --attribute {{enableDnsSupport}}
```
Output:

```
{
    "VpcId": "vpc-a01106c2",
    "EnableDnsSupport": {
        "Value": true
    }
}
```
For more information, see [DNS attributes for your VPC](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-dns.html) in the *Amazon VPC User Guide*.
Example 2: To describe the enableDnsHostnames attribute
The following describe-vpc-attribute example describes the enableDnsHostnames attribute. This attribute indicates whether the instances launched in the VPC get DNS hostnames. If this attribute is true, instances in the VPC get DNS hostnames; otherwise, they do not.

```
aws ec2 describe-vpc-attribute \
    --vpc-id {{vpc-a01106c2}} \
    --attribute {{enableDnsHostnames}}
```
Output:

```
{
    "VpcId": "vpc-a01106c2",
    "EnableDnsHostnames": {
        "Value": true
    }
}
```
For more information, see [DNS attributes for your VPC](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-dns.html) in the *Amazon VPC User Guide*.
+  For API details, see [DescribeVpcAttribute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-vpc-attribute.html) in *AWS CLI Command Reference*.

## describe-vpc-classic-link-dns-support

<a name="ec2_DescribeVpcClassicLinkDnsSupport_cli_topic"></a>

The following code example shows how to use describe-vpc-classic-link-dns-support.

AWS CLI
To describe ClassicLink DNS support for your VPCs
The following describe-vpc-classic-link-dns-support example describes the ClassicLink DNS support status of all of your VPCs.

```
aws ec2 describe-vpc-classic-link-dns-support
```
Output:

```
{
    "Vpcs": [
        {
            "VpcId": "vpc-88888888",
            "ClassicLinkDnsSupported": true
        },
        {
            "VpcId": "vpc-1a2b3c4d",
            "ClassicLinkDnsSupported": false
        }
    ]
}
```
+  For API details, see [DescribeVpcClassicLinkDnsSupport](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-vpc-classic-link-dns-support.html) in *AWS CLI Command Reference*.
