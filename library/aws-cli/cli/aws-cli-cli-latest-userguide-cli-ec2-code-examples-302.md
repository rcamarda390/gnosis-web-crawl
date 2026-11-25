---
title: "Amazon EC2 examples using AWS CLI: reset-instance-attribute"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: reset-instance-attribute."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-301.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-303.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: reset-instance-attribute.

## reset-instance-attribute

<a name="ec2_ResetInstanceAttribute_cli_topic"></a>

The following code example shows how to use reset-instance-attribute.

AWS CLI
Example 1: To reset the sourceDestCheck attribute
The following reset-instance-attribute example resets the sourceDestCheck attribute of the specified instance. The instance must be in a VPC.

```
aws ec2 reset-instance-attribute \
    --instance-id {{i-1234567890abcdef0}} \
    --attribute {{sourceDestCheck}}
```
This command produces no output.
For more information, see [NAT instances](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_NAT_Instance.html) in the *Amazon VPC User Guide*.
Example 2: To reset the kernel attribute
The following reset-instance-attribute example resets the kernel attribute of the specified instance. The instance must be in the stopped state.

```
aws ec2 reset-instance-attribute \
    --instance-id {{i-1234567890abcdef0}} \
    --attribute {{kernel}}
```
This command produces no output.
For more information, see [User provided kernels](https://docs.aws.amazon.com/linux/al2/ug/UserProvidedKernels.html) in the *Amazon Linux 2 User Guide*.
Example 3: To reset the ramdisk attribute
The following reset-instance-attribute example resets the ramdisk attribute of the specified instance. The instance must be in the stopped state.

```
aws ec2 reset-instance-attribute \
    --instance-id {{i-1234567890abcdef0}} \
    --attribute {{ramdisk}}
```
This command produces no output.
For more information, see [User provided kernels](https://docs.aws.amazon.com/linux/al2/ug/UserProvidedKernels.html) in the *Amazon Linux 2 User Guide*.
+  For API details, see [ResetInstanceAttribute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/reset-instance-attribute.html) in *AWS CLI Command Reference*.

## reset-network-interface-attribute

<a name="ec2_ResetNetworkInterfaceAttribute_cli_topic"></a>

The following code example shows how to use reset-network-interface-attribute.

AWS CLI
To reset a network interface attribute
The following reset-network-interface-attribute example resets the value of the source/destination checking attribute to true.

```
aws ec2 reset-network-interface-attribute \
    --network-interface-id {{eni-686ea200}} \
    --source-dest-check {{sourceDestCheck}}
```
This command produces no output.
For more information, see [Modify network interface attributes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/modify-network-interface-attributes.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ResetNetworkInterfaceAttribute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/reset-network-interface-attribute.html) in *AWS CLI Command Reference*.

## reset-snapshot-attribute

<a name="ec2_ResetSnapshotAttribute_cli_topic"></a>

The following code example shows how to use reset-snapshot-attribute.

AWS CLI
To reset a snapshot attribute
The following reset-snapshot-attribute example resets the create volume permissions for snapshot snap-1234567890abcdef0.

```
aws ec2 reset-snapshot-attribute \
    --snapshot-id {{snap-1234567890abcdef0}} \
    --attribute {{createVolumePermission}}
```
This command produces no output.
For more information, see [Share an Amazon EBS snapshot with other AWS accounts](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-modifying-snapshot-permissions.html) in the *Amazon EBS User Guide*.
+  For API details, see [ResetSnapshotAttribute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/reset-snapshot-attribute.html) in *AWS CLI Command Reference*.
