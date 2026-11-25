---
title: "Amazon ECS examples using AWS CLI: stop-task"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECS examples using AWS CLI: stop-task."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-38.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-40.md
---

# Amazon ECS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECS examples using AWS CLI: stop-task.

## stop-task

<a name="ecs_StopTask_cli_topic"></a>

The following code example shows how to use stop-task.

AWS CLI
To stop a task
The following stop-task example stops the specified task from running in the default cluster.

```
aws ecs stop-task \
    --task {{666fdccc2e2d4b6894dd422f4eeee8f8}}
```
Output:

```
{
    "task": {
        "taskArn": "arn:aws:ecs:us-west-2:123456789012:task/default/666fdccc2e2d4b6894dd422f4eeee8f8",
        "clusterArn": "arn:aws:ecs:us-west-2:123456789012:cluster/default",
        "taskDefinitionArn": "arn:aws:ecs:us-west-2:123456789012:task-definition/sleep360:3",
        "containerInstanceArn": "arn:aws:ecs:us-west-2:123456789012:container-instance/default/765936fadbdd46b5991a4bd70c2a43d4",
        "overrides": {
            "containerOverrides": []
        },
        "lastStatus": "STOPPED",
        "desiredStatus": "STOPPED",
        "cpu": "128",
        "memory": "128",
        "containers": [],
        "version": 2,
        "stoppedReason": "Taskfailedtostart",
        "stopCode": "TaskFailedToStart",
        "connectivity": "CONNECTED",
        "connectivityAt": 1563421494.186,
        "pullStartedAt": 1563421494.252,
        "pullStoppedAt": 1563421496.252,
        "executionStoppedAt": 1563421497,
        "createdAt": 1563421494.186,
        "stoppingAt": 1563421497.252,
        "stoppedAt": 1563421497.252,
        "group": "family:sleep360",
        "launchType": "EC2",
        "attachments": [],
        "tags": []
    }
}
```
For more information, see [Amazon ECS standalone tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/standalone-tasks.html) in the *Amazon ECS Developer Guide*.
+  For API details, see [StopTask](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/stop-task.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="ecs_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
Example 1: To tag a resource
The following tag-resource example adds a single tag to the specified resource.

```
aws ecs tag-resource \
    --resource-arn {{arn:aws:ecs:us-west-2:123456789012:cluster/MyCluster}} \
    --tags {{key=key1,value=value1}}
```
This command produces no output.
For more information, see [Tagging Amazon ECS resources](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-using-tags.html) in the *Amazon ECS Developer Guide*.
Example 2: To add multiple tags to a resource
The following tag-resource example adds multiple tags to the specified resource.

```
aws ecs tag-resource \
    --resource-arn {{arn:aws:ecs:us-west-2:123456789012:cluster/MyCluster}} \
    --tags {{key=key1,value=value1}} {{key=key2,value=value2}} {{key=key3,value=value3}}
```
This command produces no output.
For more information, see [Tagging Amazon ECS resources](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-using-tags.html) in the *Amazon ECS Developer Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="ecs_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove a tag from a resource
The following untag-resource example removes the listed tags from the specified resource.

```
aws ecs untag-resource \
    --resource-arn {{arn:aws:ecs:us-west-2:123456789012:cluster/MyCluster}} \
    --tag-keys {{key1,key2}}
```
This command produces no output.
For more information, see [Tagging Amazon ECS resources](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-using-tags.html) in the *Amazon ECS Developer Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/untag-resource.html) in *AWS CLI Command Reference*.
