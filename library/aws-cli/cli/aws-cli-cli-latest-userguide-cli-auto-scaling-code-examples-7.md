---
title: "Auto Scaling examples using AWS CLI: create-launch-configuration (cont. 4)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Auto Scaling examples using AWS CLI: create-launch-configuration (cont. 4)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-8.md
---

# Auto Scaling examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Auto Scaling examples using AWS CLI: create-launch-configuration (cont. 4).

## create-launch-configuration (cont. 4)

```
aws autoscaling create-launch-configuration \
    --launch-configuration-name {{my-lc}} \
    --image-id {{ami-04d5cc9b88example}} \
    --instance-type {{m5.large}} \
    --block-device-mappings '{{[{"DeviceName":"/dev/sdc","VirtualName":"ephemeral1"}]}}'
```
This command produces no output.
For more information, see [Instance store temporary block storage for EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html) in the *Amazon EC2 User Guide*.
For information about the syntax for quoting JSON-formatted parameter values, see [Using quotation marks with strings in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-quoting-strings.md) in the *AWS Command Line Interface User Guide*.
Example 9: To create a launch configuration and suppress a block device from attaching at launch time
The following create-launch-configuration example creates a launch configuration that suppresses a block device specified by the block device mapping of the AMI (for example, /dev/sdf).

## create-launch-configuration (cont. 5)

```
aws autoscaling create-launch-configuration \
    --launch-configuration-name {{my-lc}} \
    --image-id {{ami-04d5cc9b88example}} \
    --instance-type {{m5.large}} \
    --block-device-mappings '{{[{"DeviceName":"/dev/sdf","NoDevice":true}]}}'
```
This command produces no output.
For more information, see [Block device mappings for volumes on Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/block-device-mapping-concepts.html) in the *Amazon EC2 User Guide*.
For information about the syntax for quoting JSON-formatted parameter values, see [Using quotation marks with strings in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-quoting-strings.md) in the *AWS Command Line Interface User Guide*.
+  For API details, see [CreateLaunchConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/create-launch-configuration.html) in *AWS CLI Command Reference*.

## create-or-update-tags

<a name="auto-scaling_CreateOrUpdateTags_cli_topic"></a>

The following code example shows how to use create-or-update-tags.

AWS CLI
To create or update tags for an Auto Scaling group
The following create-or-update-tags example adds two tags to the specified Auto Scaling group.

```
aws autoscaling create-or-update-tags \
    --tags {{ResourceId=my-asg,ResourceType=auto-scaling-group,Key=Role,Value=WebServer,PropagateAtLaunch=true}} {{ResourceId=my-asg,ResourceType=auto-scaling-group,Key=Dept,Value=Research,PropagateAtLaunch=true}}
```
This command produces no output.
For more information, see [Tagging Auto Scaling groups and instances](https://docs.aws.amazon.com/autoscaling/ec2/userguide/autoscaling-tagging.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [CreateOrUpdateTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/create-or-update-tags.html) in *AWS CLI Command Reference*.
