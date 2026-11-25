---
title: "Amazon EC2 examples using AWS CLI: describe-security-group-references"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-security-group-references."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-177.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-179.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-security-group-references.

## describe-security-group-references

<a name="ec2_DescribeSecurityGroupReferences_cli_topic"></a>

The following code example shows how to use describe-security-group-references.

AWS CLI
To describe security group references
The following describe-security-group-references example describes the security group references for sg-bbbbb22222. The response indicates that security group sg-bbbbb22222 is being referenced by a security group in VPC vpc-aaaaaaaa.

```
aws ec2 describe-security-group-references \
    --group-id {{sg-bbbbb22222}}
```
Output:

```
{
    "SecurityGroupReferenceSet": [
        {
            "ReferencingVpcId": "vpc-aaaaaaaa ",
            "GroupId": "sg-bbbbb22222",
            "VpcPeeringConnectionId": "pcx-b04deed9"
        }
    ]
}
```
For more information, see [Identify your referenced security groups](https://docs.aws.amazon.com/vpc/latest/peering/vpc-peering-security-groups.html#vpc-peering-referenced-groups) in the *Amazon VPC Peering Guide*.
+  For API details, see [DescribeSecurityGroupReferences](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-security-group-references.html) in *AWS CLI Command Reference*.

## describe-security-group-rules

<a name="ec2_DescribeSecurityGroupRules_cli_topic"></a>

The following code example shows how to use describe-security-group-rules.

AWS CLI
Example 1: To describe the security group rules for a security group
The following describe-security-group-rules example describes the security group rules of a specified security group. Use the filters option to scope the results to a specific security group.

```
aws ec2 describe-security-group-rules \
    --filters Name="group-id",Values="sg-1234567890abcdef0"
```
Output:

```
{
    "SecurityGroupRules": [
        {
            "SecurityGroupRuleId": "sgr-abcdef01234567890",
            "GroupId": "sg-1234567890abcdef0",
            "GroupOwnerId": "123456789012",
            "IsEgress": false,
            "IpProtocol": "-1",
            "FromPort": -1,
            "ToPort": -1,
            "ReferencedGroupInfo": {
                "GroupId": "sg-1234567890abcdef0",
                "UserId": "123456789012"
            },
            "Tags": []
        },
        {
            "SecurityGroupRuleId": "sgr-bcdef01234567890a",
            "GroupId": "sg-1234567890abcdef0",
            "GroupOwnerId": "123456789012",
            "IsEgress": true,
            "IpProtocol": "-1",
            "FromPort": -1,
            "ToPort": -1,
            "CidrIpv6": "::/0",
            "Tags": []
        },
        {
            "SecurityGroupRuleId": "sgr-cdef01234567890ab",
            "GroupId": "sg-1234567890abcdef0",
            "GroupOwnerId": "123456789012",
            "IsEgress": true,
            "IpProtocol": "-1",
            "FromPort": -1,
            "ToPort": -1,
            "CidrIpv4": "0.0.0.0/0",
            "Tags": []
        }
    ]
}
```
Example 2: To describe a security group rule
The following describe-security-group-rules example describes the specified security group rule.

```
aws ec2 describe-security-group-rules \
    --security-group-rule-ids {{sgr-cdef01234567890ab}}
```
Output:

## describe-security-group-rules (cont. 1)

```
{
    "SecurityGroupRules": [
        {
            "SecurityGroupRuleId": "sgr-cdef01234567890ab",
            "GroupId": "sg-1234567890abcdef0",
            "GroupOwnerId": "123456789012",
            "IsEgress": true,
            "IpProtocol": "-1",
            "FromPort": -1,
            "ToPort": -1,
            "CidrIpv4": "0.0.0.0/0",
            "Tags": []
        }
    ]
}
```
For more information, see [Security group rules](https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html) in the *Amazon VPC User Guide*.
+  For API details, see [DescribeSecurityGroupRules](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-security-group-rules.html) in *AWS CLI Command Reference*.
