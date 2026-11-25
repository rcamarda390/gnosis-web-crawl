---
title: "Amazon ECS examples using AWS CLI: update-container-agent"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECS examples using AWS CLI: update-container-agent."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-42.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-44.md
---

# Amazon ECS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECS examples using AWS CLI: update-container-agent.

## update-container-agent

<a name="ecs_UpdateContainerAgent_cli_topic"></a>

The following code example shows how to use update-container-agent.

AWS CLI
To update the container agent on an Amazon ECS container instance
The following update-container-agent example updates the container agent on the specified container instance in the default cluster.

```
aws ecs update-container-agent \
    --cluster {{default}} \
    --container-instance {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "containerInstance": {
        "status": "ACTIVE",
        "agentUpdateStatus": "PENDING",
        "versionInfo": {
            "agentVersion": "1.0.0",
            "agentHash": "4023248",
            "dockerVersion": "DockerVersion: 1.5.0"
        }
    }
}
```
For more information, see [Updating the Amazon ECS container agent](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-agent-update.html) in the *Amazon ECS Developer Guide*.
+  For API details, see [UpdateContainerAgent](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/update-container-agent.html) in *AWS CLI Command Reference*.

## update-container-instances-state

<a name="ecs_UpdateContainerInstancesState_cli_topic"></a>

The following code example shows how to use update-container-instances-state.

AWS CLI
To update the state of a container instance
The following update-container-instances-state example updates the state of the specified container instance to DRAINING which will remove it from the cluster is it registered to.

```
aws ecs update-container-instances-state \
    --container-instances {{765936fadbdd46b5991a4bd70c2a43d4}} \
    --status {{DRAINING}}
```
Output:
