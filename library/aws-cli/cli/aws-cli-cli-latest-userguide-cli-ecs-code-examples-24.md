---
title: "Amazon ECS examples using AWS CLI: describe-tasks (cont. 4)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECS examples using AWS CLI: describe-tasks (cont. 4)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-23.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-25.md
---

# Amazon ECS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECS examples using AWS CLI: describe-tasks (cont. 4).

## describe-tasks (cont. 4)

For more information, see [Amazon ECS Task Definitions](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_definitions.html) in the *Amazon ECS Developer Guide*.
+  For API details, see [DescribeTasks](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/describe-tasks.html) in *AWS CLI Command Reference*.

## execute-command

<a name="ecs_ExecuteCommand_cli_topic"></a>

The following code example shows how to use execute-command.

AWS CLI
To run an interactive /bin/sh command
The following execute-command example runs an interactive /bin/sh command against a container named MyContainer for a task with an id of arn:aws:ecs:us-west-2:123456789012:task/MyCluster/d789e94343414c25b9f6bd59eEXAMPLE.

```
aws ecs execute-command \
    --cluster {{MyCluster}} \
    --task {{arn:aws:ecs:us-west-2:123456789012:task/MyCluster/d789e94343414c25b9f6bd59eEXAMPLE}} \
    --container {{MyContainer}} \
    --interactive \
    --command {{"/bin/sh"}}
```
This command produces no output.
For more information, see [Using Amazon ECS Exec for debugging](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-exec.html) in the *Amazon ECS Developer Guide*.
+  For API details, see [ExecuteCommand](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/execute-command.html) in *AWS CLI Command Reference*.

## get-task-protection

<a name="ecs_GetTaskProtection_cli_topic"></a>

The following code example shows how to use get-task-protection.

AWS CLI
To retrieve the protection status of a task in an ECS service
The following get-task-protection example retrieves the protection status of ECS tasks that belong to Amazon ECS service.

```
aws ecs get-task-protection \
    --cluster {{ECS-project-update-cluster}} \
    --tasks {{c43ed3b1331041f289316f958adb6a24}}
```
Output:

```
{
    "protectedTasks": [
        {
            "taskArn": "arn:aws:ecs:us-west-2:123456789012:task/c43ed3b1331041f289316f958adb6a24",
            "protectionEnabled": false
        }
    ],
    "failures": []
}
```
For more formation on task protection, see [Protect your Amazon ECS tasks from being terminated by scale-in events](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-scale-in-protection.html) in the *Amazon ECS Developer Guide*.
+  For API details, see [GetTaskProtection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/get-task-protection.html) in *AWS CLI Command Reference*.
