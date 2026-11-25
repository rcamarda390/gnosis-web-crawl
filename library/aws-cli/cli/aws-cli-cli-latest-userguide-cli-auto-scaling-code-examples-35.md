---
title: "Auto Scaling examples using AWS CLI: record-lifecycle-action-heartbeat"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Auto Scaling examples using AWS CLI: record-lifecycle-action-heartbeat."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-34.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-36.md
---

# Auto Scaling examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Auto Scaling examples using AWS CLI: record-lifecycle-action-heartbeat.

## record-lifecycle-action-heartbeat

<a name="auto-scaling_RecordLifecycleActionHeartbeat_cli_topic"></a>

The following code example shows how to use record-lifecycle-action-heartbeat.

AWS CLI
To record a lifecycle action heartbeat
The following record-lifecycle-action-heartbeat example records a lifecycle action heartbeat to keep the instance in a pending state.

```
aws autoscaling record-lifecycle-action-heartbeat \
    --lifecycle-hook-name {{my-launch-hook}} \
    --auto-scaling-group-name {{my-asg}} \
    --lifecycle-action-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Amazon EC2 Auto Scaling lifecycle hooks](https://docs.aws.amazon.com/autoscaling/ec2/userguide/lifecycle-hooks.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [RecordLifecycleActionHeartbeat](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/record-lifecycle-action-heartbeat.html) in *AWS CLI Command Reference*.

## resume-processes

<a name="auto-scaling_ResumeProcesses_cli_topic"></a>

The following code example shows how to use resume-processes.

AWS CLI
To resume suspended processes
The following resume-processes example resumes the specified suspended scaling process for the specified Auto Scaling group.

```
aws autoscaling resume-processes \
    --auto-scaling-group-name {{my-asg}} \
    --scaling-processes {{AlarmNotification}}
```
This command produces no output.
For more information, see [Suspending and resuming scaling processes](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-suspend-resume-processes.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [ResumeProcesses](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/resume-processes.html) in *AWS CLI Command Reference*.

## rollback-instance-refresh

<a name="auto-scaling_RollbackInstanceRefresh_cli_topic"></a>

The following code example shows how to use rollback-instance-refresh.

AWS CLI
To roll back an instance refresh
The following rollback-instance-refresh example rolls back an in-progress instance refresh for the specified Auto Scaling group.

```
aws autoscaling rollback-instance-refresh \
    --auto-scaling-group-name {{my-asg}}
```
Output:

```
{
    "InstanceRefreshId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Undo changes with a rollback](https://docs.aws.amazon.com/autoscaling/ec2/userguide/instance-refresh-rollback.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [RollbackInstanceRefresh](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/rollback-instance-refresh.html) in *AWS CLI Command Reference*.

## set-desired-capacity

<a name="auto-scaling_SetDesiredCapacity_cli_topic"></a>

The following code example shows how to use set-desired-capacity.

AWS CLI
To set the desired capacity for an Auto Scaling group
The following set-desired-capacity example sets the desired capacity for the specified Auto Scaling group.

```
aws autoscaling set-desired-capacity \
    --auto-scaling-group-name {{my-asg}} \
    --desired-capacity {{2}} \
    --honor-cooldown
```
This command produces no output.
This command returns to the prompt if successful.
For more information, see [Manual scaling for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-scaling-manually.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [SetDesiredCapacity](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/set-desired-capacity.html) in *AWS CLI Command Reference*.
