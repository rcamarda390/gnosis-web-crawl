---
title: "Auto Scaling examples using AWS CLI: delete-auto-scaling-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Auto Scaling examples using AWS CLI: delete-auto-scaling-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-9.md
---

# Auto Scaling examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Auto Scaling examples using AWS CLI: delete-auto-scaling-group.

## delete-auto-scaling-group

<a name="auto-scaling_DeleteAutoScalingGroup_cli_topic"></a>

The following code example shows how to use delete-auto-scaling-group.

AWS CLI
Example 1: To delete the specified Auto Scaling group
The following delete-auto-scaling-group example deletes the specified Auto Scaling group.

```
aws autoscaling delete-auto-scaling-group \
    --auto-scaling-group-name {{my-asg}}
```
This command produces no output.
For more information, see [Deleting your Auto Scaling infrastructure](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-process-shutdown.html) in the *Amazon EC2 Auto Scaling User Guide*.
Example 2: To force delete the specified Auto Scaling group
The following delete-auto-scaling-group example deletes the specified Auto Scaling group without waiting for the instances in the group to terminate by using the --force-delete option.

```
aws autoscaling delete-auto-scaling-group \
    --auto-scaling-group-name {{my-asg}} \
    --force-delete
```
This command produces no output.
For more information, see [Deleting your Auto Scaling infrastructure](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-process-shutdown.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [DeleteAutoScalingGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/delete-auto-scaling-group.html) in *AWS CLI Command Reference*.

## delete-launch-configuration

<a name="auto-scaling_DeleteLaunchConfiguration_cli_topic"></a>

The following code example shows how to use delete-launch-configuration.

AWS CLI
To delete a launch configuration
The following delete-launch-configuration example deletes the specified launch configuration.

```
aws autoscaling delete-launch-configuration \
    --launch-configuration-name {{my-launch-config}}
```
This command produces no output.
For more information, see [Deleting your Auto Scaling infrastructure](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-process-shutdown.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [DeleteLaunchConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/delete-launch-configuration.html) in *AWS CLI Command Reference*.

## delete-lifecycle-hook

<a name="auto-scaling_DeleteLifecycleHook_cli_topic"></a>

The following code example shows how to use delete-lifecycle-hook.

AWS CLI
To delete a lifecycle hook
The following delete-lifecycle-hook example deletes the specified lifecycle hook.

```
aws autoscaling delete-lifecycle-hook \
    --lifecycle-hook-name {{my-lifecycle-hook}} \
    --auto-scaling-group-name {{my-asg}}
```
This command produces no output.
For more information, see [Amazon EC2 Auto Scaling lifecycle hooks](https://docs.aws.amazon.com/autoscaling/ec2/userguide/lifecycle-hooks.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [DeleteLifecycleHook](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/delete-lifecycle-hook.html) in *AWS CLI Command Reference*.

## delete-notification-configuration

<a name="auto-scaling_DeleteNotificationConfiguration_cli_topic"></a>

The following code example shows how to use delete-notification-configuration.

AWS CLI
To delete an Auto Scaling notification
The following delete-notification-configuration example deletes the specified notification from the specified Auto Scaling group.

```
aws autoscaling delete-notification-configuration \
    --auto-scaling-group-name {{my-asg}} \
    --topic-arn {{arn:aws:sns:us-west-2:123456789012:my-sns-topic}}
```
This command produces no output.
For more information, see [Delete the notification configuration](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ASGettingNotifications.html#delete-settingupnotifications) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [DeleteNotificationConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/delete-notification-configuration.html) in *AWS CLI Command Reference*.
