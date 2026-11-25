---
title: "Amazon ECS examples using AWS CLI: create-cluster"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECS examples using AWS CLI: create-cluster."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-3.md
---

# Amazon ECS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECS examples using AWS CLI: create-cluster.

## create-cluster

<a name="ecs_CreateCluster_cli_topic"></a>

The following code example shows how to use create-cluster.

AWS CLI
Example 1: To create a new cluster
The following create-cluster example creates a cluster named MyCluster and enables CloudWatch Container Insights with enhanced observability.

```
aws ecs create-cluster \
    --cluster-name {{MyCluster}} \
    --settings {{name=containerInsights,value=enhanced}}
```
Output:

```
{
    "cluster": {
        "clusterArn": "arn:aws:ecs:us-west-2:123456789012:cluster/MyCluster",
        "clusterName": "MyCluster",
        "status": "ACTIVE",
        "registeredContainerInstancesCount": 0,
        "pendingTasksCount": 0,
        "runningTasksCount": 0,
        "activeServicesCount": 0,
        "statistics": [],
        "settings": [
            {
                "name": "containerInsights",
                "value": "enhanced"
            }
        ],
        "tags": []
    }
}
```
For more information, see [Creating an Amazon ECS cluster for Fargate workloads](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/create-cluster-console-v2.html) in the *Amazon ECS Developer Guide*.
Example 2: To create a new cluster using capacity providers
The following create-cluster example creates a cluster and associates two existing capacity providers with it. The create-capacity-provider command is used to create a capacity provider. Specifying a default capacity provider strategy is optional, but recommended. In this example, we create a cluster named MyCluster and associate the MyCapacityProvider1 and MyCapacityProvider2 capacity providers with it. A default capacity provider strategy is specified that spreads the tasks evenly across both capacity providers.

## create-cluster (cont. 1)

```
aws ecs create-cluster \
    --cluster-name {{MyCluster}} \
    --capacity-providers {{MyCapacityProvider1}} {{MyCapacityProvider2}} \
    --default-capacity-provider-strategy {{capacityProvider=MyCapacityProvider1,weight=1}} {{capacityProvider=MyCapacityProvider2,weight=1}}
```
Output:
