---
title: "Amazon EC2 examples using AWS CLI: disassociate-iam-instance-profile"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: disassociate-iam-instance-profile."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-221.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-223.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: disassociate-iam-instance-profile.

## disassociate-iam-instance-profile

<a name="ec2_DisassociateIamInstanceProfile_cli_topic"></a>

The following code example shows how to use disassociate-iam-instance-profile.

AWS CLI
To disassociate an IAM instance profile
The following disassociate-iam-instance-profile example disassociates an IAM instance profile with the association ID iip-assoc-05020b59952902f5f.

```
aws ec2 disassociate-iam-instance-profile \
    --association-id {{iip-assoc-05020b59952902f5f}}
```
Output:

```
{
    "IamInstanceProfileAssociation": {
        "InstanceId": "i-123456789abcde123",
        "State": "disassociating",
        "AssociationId": "iip-assoc-05020b59952902f5f",
        "IamInstanceProfile": {
            "Id": "AIPAI5IVIHMFFYY2DKV5Y",
            "Arn": "arn:aws:iam::123456789012:instance-profile/admin-role"
        }
    }
}
```
For more information, see [IAM roles for Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/iam-roles-for-amazon-ec2.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DisassociateIamInstanceProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disassociate-iam-instance-profile.html) in *AWS CLI Command Reference*.

## disassociate-instance-event-window

<a name="ec2_DisassociateInstanceEventWindow_cli_topic"></a>

The following code example shows how to use disassociate-instance-event-window.

AWS CLI
Example 1: To disassociate one or more instances from an event window
The following disassociate-instance-event-window example disassociates one or more instances from an event window. Specify the instance-event-window-id parameter to specify the event window. To disassociate instances, specify the association-target parameter, and for the parameter values, specify one or more instance IDs.

```
aws ec2 disassociate-instance-event-window \
    --instance-event-window-id {{iew-0abcdef1234567890}} \
    --association-target {{"InstanceIds=i-1234567890abcdef0,i-0598c7d356eba48d7"}}
```
Output:

```
{
    "InstanceEventWindow": {
        "InstanceEventWindowId": "iew-0abcdef1234567890",
        "Name": "myEventWindowName",
        "CronExpression": "* 21-23 * * 2,3",
        "AssociationTarget": {
            "InstanceIds": [],
            "Tags": [],
            "DedicatedHostIds": []
        },
        "State": "creating"
    }
}
```
For more information about event window constraints, see [Considerations](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/event-windows.html#event-windows-considerations) in the *Amazon EC2 User Guide*.
Example 2: To disassociate instance tags from an event window
The following disassociate-instance-event-window example disassociates instance tags from an event window. Specify the instance-event-window-id parameter to specify the event window. To disassociate instance tags, specify the association-target parameter, and for the parameter values, specify one or more tags.

```
aws ec2 disassociate-instance-event-window \
    --instance-event-window-id {{iew-0abcdef1234567890}} \
    --association-target {{"InstanceTags=[{Key=k2,Value=v2},{Key=k1,Value=v1}]"}}
```
Output:
