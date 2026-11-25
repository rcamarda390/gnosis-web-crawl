---
title: "Auto Scaling examples using AWS CLI: delete-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Auto Scaling examples using AWS CLI: delete-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-10.md
---

# Auto Scaling examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Auto Scaling examples using AWS CLI: delete-policy.

## delete-policy

<a name="auto-scaling_DeletePolicy_cli_topic"></a>

The following code example shows how to use delete-policy.

AWS CLI
To delete a scaling policy
The following delete-policy example deletes the specified scaling policy.

```
aws autoscaling delete-policy \
    --auto-scaling-group-name {{my-asg}} \
    --policy-name {{alb1000-target-tracking-scaling-policy}}
```
This command produces no output.
For more information, see [Delete a scaling policy for an Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/deleting-scaling-policy.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [DeletePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/delete-policy.html) in *AWS CLI Command Reference*.

## delete-scheduled-action

<a name="auto-scaling_DeleteScheduledAction_cli_topic"></a>

The following code example shows how to use delete-scheduled-action.

AWS CLI
To delete a scheduled action from an Auto Scaling group
The following delete-scheduled-action example deletes the specified scheduled action from the specified Auto Scaling group.

```
aws autoscaling delete-scheduled-action \
    --auto-scaling-group-name {{my-asg}} \
    --scheduled-action-name {{my-scheduled-action}}
```
This command produces no output.
For more information, see [Scheduled scaling for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-scheduled-scaling.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [DeleteScheduledAction](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/delete-scheduled-action.html) in *AWS CLI Command Reference*.

## delete-tags

<a name="auto-scaling_DeleteTags_cli_topic"></a>

The following code example shows how to use delete-tags.

AWS CLI
To delete a tag from an Auto Scaling group
The following delete-tags example deletes the specified tag from the specified Auto Scaling group.

```
aws autoscaling delete-tags \
    --tags {{ResourceId=my-asg,ResourceType=auto-scaling-group,Key=Dept,Value=Research}}
```
This command produces no output.
For more information, see [Tagging Auto Scaling groups and instances](https://docs.aws.amazon.com/autoscaling/ec2/userguide/autoscaling-tagging.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [DeleteTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/delete-tags.html) in *AWS CLI Command Reference*.

## delete-warm-pool

<a name="auto-scaling_DeleteWarmPool_cli_topic"></a>

The following code example shows how to use delete-warm-pool.

AWS CLI
Example 1: To delete a warm pool
The following delete-warm-pool example deletes the warm pool for the specified Auto Scaling group.

```
aws autoscaling delete-warm-pool \
    --auto-scaling-group-name {{my-asg}}
```
This command produces no output.
For more information, see [Warm pools for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-warm-pools.html) in the *Amazon EC2 Auto Scaling User Guide*.
Example 2: To force delete a warm pool
The following delete-warm-pool example deletes the warm pool for the specified Auto Scaling group without waiting for its instances to terminate by using the --force-delete option.

```
aws autoscaling delete-warm-pool \
    --auto-scaling-group-name {{my-asg}} \
    --force-delete
```
This command produces no output.
For more information, see [Warm pools for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-warm-pools.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [DeleteWarmPool](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/delete-warm-pool.html) in *AWS CLI Command Reference*.
