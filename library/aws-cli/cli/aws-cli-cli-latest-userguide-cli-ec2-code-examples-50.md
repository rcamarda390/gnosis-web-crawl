---
title: "Amazon EC2 examples using AWS CLI: create-route (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: create-route (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-49.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-51.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: create-route (cont. 1).

## create-route (cont. 1)

```
{
    "Return": true
}
```
For more information, see [Enable outbound IPv6 traffic using an egress-only internet gateway](https://docs.aws.amazon.com/vpc/latest/userguide/egress-only-internet-gateway.html) in the *Amazon VPC User Guide*.
+  For API details, see [CreateRoute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-route.html) in *AWS CLI Command Reference*.

## create-security-group

<a name="ec2_CreateSecurityGroup_cli_topic"></a>

The following code example shows how to use create-security-group.

AWS CLI
Example 1: To create a security group for EC2-Classic
The following create-security-group example creates a security group named MySecurityGroup.

```
aws ec2 create-security-group \
    --group-name {{MySecurityGroup}} \
    --description {{"My security group"}}
```
Output:

```
{
    "GroupId": "sg-903004f8"
}
```
For more information, see [Amazon EC2 security groups for your EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security-groups.html) in the *Amazon EC2 User Guide*.
Example 2: To create a security group for EC2-VPC
The following create-security-group example creates a security group named MySecurityGroup for the specified VPC.

```
aws ec2 create-security-group \
    --group-name {{MySecurityGroup}} \
    --description {{"My security group"}} \
    --vpc-id {{vpc-1a2b3c4d}}
```
Output:

```
{
    "GroupId": "sg-903004f8"
}
```
For more information, see [Creating, configuring, and deleting Amazon EC2 security groups in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-ec2-sg.md) in the *AWS Command Line Interface User Guide*.
+  For API details, see [CreateSecurityGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-security-group.html) in *AWS CLI Command Reference*.

## create-snapshot

<a name="ec2_CreateSnapshot_cli_topic"></a>

The following code example shows how to use create-snapshot.

AWS CLI
Example 1: To create a snapshot
The following create-snapshot example creates a snapshot of the volume with a volume ID of vol-1234567890abcdef0 and a short description to identify the snapshot.

```
aws ec2 create-snapshot \
    --volume-id {{vol-1234567890abcdef0}} \
    --description {{"This is my root volume snapshot"}}
```
Output:

```
{
    "Description": "This is my root volume snapshot",
    "Tags": [],
    "Encrypted": false,
    "VolumeId": "vol-1234567890abcdef0",
    "State": "pending",
    "VolumeSize": 8,
    "StartTime": "2018-02-28T21:06:01.000Z",
    "Progress": "",
    "OwnerId": "123456789012",
    "SnapshotId": "snap-0abcdef1234567890"
}
```
For more information, see [Create Amazon EBS snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-creating-snapshot.html) in the *Amazon EBS User Guide*.
Example 2: To create a snapshot with tags
The following create-snapshot example creates a snapshot and applies two tags: purpose=prod and costcenter=123.

```
aws ec2 create-snapshot \
    --volume-id {{vol-1234567890abcdef0}} \
    --description '{{Prod backup}}' \
    --tag-specifications '{{ResourceType=snapshot,Tags=[{Key=purpose,Value=prod},{Key=costcenter,Value=123}]}}'
```
Output:

## create-snapshot (cont. 1)

```
{
    "Description": "Prod backup",
    "Tags": [
        {
            "Value": "prod",
            "Key": "purpose"
        },
        {
            "Value": "123",
            "Key": "costcenter"
        }
    ],
    "Encrypted": false,
    "VolumeId": "vol-1234567890abcdef0",
    "State": "pending",
    "VolumeSize": 8,
    "StartTime": "2018-02-28T21:06:06.000Z",
    "Progress": "",
    "OwnerId": "123456789012",
    "SnapshotId": "snap-09ed24a70bc19bbe4"
}
```
For more information, see [Create Amazon EBS snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-creating-snapshot.html) in the *Amazon EBS User Guide*.
+  For API details, see [CreateSnapshot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-snapshot.html) in *AWS CLI Command Reference*.
