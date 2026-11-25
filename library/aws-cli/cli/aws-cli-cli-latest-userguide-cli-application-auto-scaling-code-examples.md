---
title: "Application Auto Scaling examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_application-auto-scaling_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Application Auto Scaling examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-application-auto-scaling-code-examples-2.md
---

# Application Auto Scaling examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_application-auto-scaling_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Application Auto Scaling examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Application Auto Scaling.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## delete-scaling-policy

<a name="application-auto-scaling_DeleteScalingPolicy_cli_topic"></a>

The following code example shows how to use delete-scaling-policy.

AWS CLI
To delete a scaling policy
The following delete-scaling-policy example deletes a scaling policy for the Amazon ECS service web-app running in the default cluster.

```
aws application-autoscaling delete-scaling-policy \
    --policy-name {{web-app-cpu-lt-25}} \
    --scalable-dimension {{ecs:service:DesiredCount}} \
    --resource-id {{service/default/web-app}} \
    --service-namespace {{ecs}}
```
This command produces no output.
For more information, see [Delete a step scaling policy for Application Auto Scaling using the AWS CLI](https://docs.aws.amazon.com/autoscaling/application/userguide/delete-step-scaling-policy.html) in the *Application Auto Scaling User Guide*.
+  For API details, see [DeleteScalingPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/application-autoscaling/delete-scaling-policy.html) in *AWS CLI Command Reference*.

## delete-scheduled-action

<a name="application-auto-scaling_DeleteScheduledAction_cli_topic"></a>

The following code example shows how to use delete-scheduled-action.

AWS CLI
To delete a scheduled action
The following delete-scheduled-action example deletes the specified scheduled action from the specified Amazon AppStream 2.0 fleet.

```
aws application-autoscaling delete-scheduled-action \
    --service-namespace {{appstream}} \
    --scalable-dimension {{appstream:fleet:DesiredCapacity}} \
    --resource-id {{fleet/sample-fleet}} \
    --scheduled-action-name {{my-recurring-action}}
```
This command produces no output.
For more information, see [Scheduled Scaling](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-scheduled-scaling.html) in the *Application Auto Scaling User Guide*.
+  For API details, see [DeleteScheduledAction](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/application-autoscaling/delete-scheduled-action.html) in *AWS CLI Command Reference*.
