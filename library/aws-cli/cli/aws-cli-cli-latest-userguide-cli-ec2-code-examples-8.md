---
title: "Amazon EC2 examples using AWS CLI: associate-dhcp-options"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: associate-dhcp-options."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-9.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: associate-dhcp-options.

## associate-dhcp-options

<a name="ec2_AssociateDhcpOptions_cli_topic"></a>

The following code example shows how to use associate-dhcp-options.

AWS CLI
Example 1: To associate a DHCP options set with your VPC
The following associate-dhcp-options example associates the specified DHCP options set with the specified VPC.

```
aws ec2 associate-dhcp-options \
    --dhcp-options-id {{dopt-d9070ebb}} \
    --vpc-id {{vpc-a01106c2}}
```
This command produces no output.
For more information, see [Work with DHCP option sets](https://docs.aws.amazon.com/vpc/latest/userguide/DHCPOptionSet.html) in the *Amazon VPC User Guide*.
Example 2: To associate the default DHCP options set with your VPC
The following associate-dhcp-options example associates the default DHCP options set with the specified VPC.

```
aws ec2 associate-dhcp-options \
    --dhcp-options-id {{default}} \
    --vpc-id {{vpc-a01106c2}}
```
This command produces no output.
For more information, see [Work with DHCP option sets](https://docs.aws.amazon.com/vpc/latest/userguide/DHCPOptionSet.html) in the *Amazon VPC User Guide*.
+  For API details, see [AssociateDhcpOptions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/associate-dhcp-options.html) in *AWS CLI Command Reference*.

## associate-iam-instance-profile

<a name="ec2_AssociateIamInstanceProfile_cli_topic"></a>

The following code example shows how to use associate-iam-instance-profile.

AWS CLI
To associate an IAM instance profile with an instance
The following associate-iam-instance-profile example associates an IAM instance profile named admin-role with instance i-123456789abcde123.

```
aws ec2 associate-iam-instance-profile \
    --instance-id {{i-123456789abcde123}} \
    --iam-instance-profile {{Name=admin-role}}
```
Output:

```
{
    "IamInstanceProfileAssociation": {
        "InstanceId": "i-123456789abcde123",
        "State": "associating",
        "AssociationId": "iip-assoc-0e7736511a163c209",
        "IamInstanceProfile": {
            "Id": "AIPAJBLK7RKJKWDXVHIEC",
            "Arn": "arn:aws:iam::123456789012:instance-profile/admin-role"
        }
    }
}
```
For more information, see [Attach an IAM role to an instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/attach-iam-role.html) in the *Amazon EC2 User Guide*.
+  For API details, see [AssociateIamInstanceProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/associate-iam-instance-profile.html) in *AWS CLI Command Reference*.
