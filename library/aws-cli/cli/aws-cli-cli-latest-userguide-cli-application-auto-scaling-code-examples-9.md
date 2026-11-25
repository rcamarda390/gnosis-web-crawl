---
title: "Application Auto Scaling examples using AWS CLI: put-scheduled-action"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_application-auto-scaling_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Application Auto Scaling examples using AWS CLI: put-scheduled-action."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-application-auto-scaling-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-application-auto-scaling-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-application-auto-scaling-code-examples-10.md
---

# Application Auto Scaling examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_application-auto-scaling_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Application Auto Scaling examples using AWS CLI: put-scheduled-action.

## put-scheduled-action

<a name="application-auto-scaling_PutScheduledAction_cli_topic"></a>

The following code example shows how to use put-scheduled-action.

AWS CLI
To add a scheduled action to a DynamoDB table
The following put-scheduled-action example adds a scheduled action to a DynamoDB table called TestTable to scale out on a recurring schedule. On the specified schedule (every day at 12:15pm UTC), if the current capacity is below the value specified for MinCapacity, Application Auto Scaling scales out to the value specified by MinCapacity.

```
aws application-autoscaling put-scheduled-action \
    --service-namespace {{dynamodb}} \
    --scheduled-action-name {{my-recurring-action}} \
    --schedule {{"cron(15 12 * * ? *)"}} \
    --resource-id {{table/TestTable}} \
    --scalable-dimension {{dynamodb:table:WriteCapacityUnits}} \
    --scalable-target-action {{MinCapacity=6}}
```
This command produces no output.
For more information, see [Scheduled scaling for Application Auto Scaling](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-scheduled-scaling.html) in the *Application Auto Scaling User Guide*.
+  For API details, see [PutScheduledAction](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/application-autoscaling/put-scheduled-action.html) in *AWS CLI Command Reference*.

## register-scalable-target

<a name="application-auto-scaling_RegisterScalableTarget_cli_topic"></a>

The following code example shows how to use register-scalable-target.

AWS CLI
Example 1: To register an ECS service as a scalable target
The following register-scalable-target example registers an Amazon ECS service with Application Auto Scaling. It also adds a tag with the key name environment and the value production to the scalable target.

```
aws application-autoscaling register-scalable-target \
    --service-namespace {{ecs}} \
    --scalable-dimension {{ecs:service:DesiredCount}} \
    --resource-id {{service/default/web-app}} \
    --min-capacity {{1}} \
    --max-capacity {{10}} \
    --tags {{environment=production}}
```
Output:

```
{
    "ScalableTargetARN": "arn:aws:application-autoscaling:us-west-2:123456789012:scalable-target/1234abcd56ab78cd901ef1234567890ab123"
}
```
For examples for other AWS services and custom resources, see the topics in [AWS services that you can use with Application Auto Scaling](https://docs.aws.amazon.com/autoscaling/application/userguide/integrated-services-list.html) in the *Application Auto Scaling User Guide*.
Example 2: To suspend scaling activities for a scalable target
The following register-scalable-target example suspends scaling activities for an existing scalable target.

```
aws application-autoscaling register-scalable-target \
    --service-namespace {{dynamodb}} \
    --scalable-dimension {{dynamodb:table:ReadCapacityUnits}} \
    --resource-id {{table/my-table}} \
    --suspended-state {{DynamicScalingInSuspended=true,DynamicScalingOutSuspended=true,ScheduledScalingSuspended=true}}
```
Output:
