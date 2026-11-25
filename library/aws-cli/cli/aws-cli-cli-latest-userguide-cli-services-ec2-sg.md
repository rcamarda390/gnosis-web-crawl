---
title: "Creating, configuring, and deleting Amazon EC2 security groups in the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-ec2-sg.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Creating, configuring, and deleting Amazon EC2 security groups in the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-ec2-sg-2.md
---

# Creating, configuring, and deleting Amazon EC2 security groups in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-ec2-sg.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Creating, configuring, and deleting Amazon EC2 security groups in the AWS CLI.

You can create a security group for your Amazon Elastic Compute Cloud (Amazon EC2) instances that essentially operates as a firewall, with rules that determine what network traffic can enter and leave.

Use the AWS Command Line Interface (AWS CLI) to create a security group, add rules to existing security groups, and delete security groups.

Note
For additional command examples, see the [AWS CLI reference guide](https://docs.aws.amazon.com/cli/latest/reference/index.html).

Topics
+ Prerequisites
+ Create a security group
+ Add rules to your security group
+ Delete your security group
+ References

## Prerequisites

<a name="cli-services-ec2-sg-prereqs"></a>

To run the ec2 commands, you need to:
+ Install and configure the AWS CLI. For more information, see [Installing or updating to the latest version of the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install.md) and [Authentication and access credentials for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-authentication.md).
+ Set your IAM permissions to allow for Amazon EC2 access. For more information about IAM permissions for Amazon EC2, see [IAM policies for Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/iam-policies-for-amazon-ec2.html) in the *Amazon EC2 User Guide*.

## Create a security group

<a name="creating-a-security-group"></a>

You can create security groups associated with virtual private clouds (VPCs) .

The following [aws ec2 create-security-group](https://docs.aws.amazon.com/cli/latest/reference/ec2/create-security-group.html) example shows how to create a security group for a specified VPC.

```
$ aws ec2 create-security-group --group-name {{my-sg}} --description "{{My security group}}" --vpc-id {{vpc-1a2b3c4d}}
{
    "GroupId": "sg-903004f8"
}
```

To view the initial information for a security group, run the [aws ec2 describe-security-groups](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-security-groups.html) command. You can reference an EC2-VPC security group only by its vpc-id, not its name.

```
$ aws ec2 describe-security-groups --group-ids {{sg-903004f8}}
{
    "SecurityGroups": [
        {
            "IpPermissionsEgress": [
                {
                    "IpProtocol": "-1",
                    "IpRanges": [
                        {
                            "CidrIp": "0.0.0.0/0"
                        }
                    ],
                    "UserIdGroupPairs": []
                }
            ],
            "Description": "My security group"
            "IpPermissions": [],
            "GroupName": "my-sg",
            "VpcId": "vpc-1a2b3c4d",
            "OwnerId": "123456789012",
            "GroupId": "sg-903004f8"
        }
    ]
}
```
