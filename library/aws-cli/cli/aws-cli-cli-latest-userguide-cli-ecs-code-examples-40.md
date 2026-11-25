---
title: "Amazon ECS examples using AWS CLI: update-capacity-provider"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECS examples using AWS CLI: update-capacity-provider."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-39.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-41.md
---

# Amazon ECS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECS examples using AWS CLI: update-capacity-provider.

## update-capacity-provider

<a name="ecs_UpdateCapacityProvider_cli_topic"></a>

The following code example shows how to use update-capacity-provider.

AWS CLI
To update the capacity provider in an ECS cluster
The following update-capacity-provider example shows how we can modify the parameters of the capacity provider in an ECS cluster.

```
aws ecs update-capacity-provider \
    --name {{Infra-ECS-Cluster-ECS-project-update-cluster-d6bb6d5b-EC2CapacityProvider-3fIpdkLywwFt}} \
    --auto-scaling-group-provider {{"managedScaling={status=DISABLED,targetCapacity=50,minimumScalingStepSize=2,maximumScalingStepSize=30,instanceWarmupPeriod=200},managedTerminationProtection=DISABLED,managedDraining=DISABLED"}}
```
Output:

## update-capacity-provider (cont. 1)

```
{
    "capacityProvider": {
        "capacityProviderArn": "arn:aws:ecs:us-west-2:123456789012:capacity-provider/Infra-ECS-Cluster-ECS-project-update-cluster-d6bb6d5b-EC2CapacityProvider-3fIpdkLywwFt",
        "name": "Infra-ECS-Cluster-ECS-project-update-cluster-d6bb6d5b-EC2CapacityProvider-3fIpdkLywwFt",
        "status": "ACTIVE",
        "autoScalingGroupProvider": {
            "autoScalingGroupArn": "arn:aws:autoscaling:us-west-2:123456789012:autoScalingGroup:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111:autoScalingGroupName/Infra-ECS-Cluster-ECS-project-update-cluster-d6bb6d5b-ECSAutoScalingGroup-f44jrQHS2nRB",
            "managedScaling": {
                "status": "ENABLED",
                "targetCapacity": 100,
                "minimumScalingStepSize": 1,
                "maximumScalingStepSize": 10000,
                "instanceWarmupPeriod": 300
            },
            "managedTerminationProtection": "DISABLED",
            "managedDraining": "ENABLED"
        },
        "updateStatus": "UPDATE_IN_PROGRESS",
        "tags": []
    }
}
```
For more information on Capacity Provider, see [Amazon ECS capacity providers for the EC2 launch type](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/asg-capacity-providers.html) in the *Amazon ECS Developer Guide*.
+  For API details, see [UpdateCapacityProvider](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/update-capacity-provider.html) in *AWS CLI Command Reference*.

## update-cluster-settings

<a name="ecs_UpdateClusterSettings_cli_topic"></a>

The following code example shows how to use update-cluster-settings.

AWS CLI
To modify the settings for your cluster
The following update-cluster-settings example enables CloudWatch Container Insights with enhanced observability for the MyCluster cluster.

```
aws ecs update-cluster-settings \
    --cluster {{MyCluster}} \
    --settings {{name=containerInsights,value=enhanced}}
```
Output:

```
{
    "cluster": {
        "clusterArn": "arn:aws:ecs:us-esat-1:123456789012:cluster/MyCluster",
        "clusterName": "default",
        "status": "ACTIVE",
        "registeredContainerInstancesCount": 0,
        "runningTasksCount": 0,
        "pendingTasksCount": 0,
        "activeServicesCount": 0,
        "statistics": [],
        "tags": [],
        "settings": [
            {
                "name": "containerInsights",
                "value": "enhanced"
            }
        ]
    }
}
```
For more information, see [Modifying Account Settings](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-modifying-longer-id-settings.html) in the *Amazon ECS Developer Guide*.
+  For API details, see [UpdateClusterSettings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/update-cluster-settings.html) in *AWS CLI Command Reference*.

## update-cluster

<a name="ecs_UpdateCluster_cli_topic"></a>

The following code example shows how to use update-cluster.

AWS CLI
Example 1: To update an ECS cluster to enable containerInsights
The following update-cluster example updates the containerInsights value to enabled in an already created cluster. By default, it is disabled.

```
aws ecs update-cluster \
    --cluster {{ECS-project-update-cluster}} \
    --settings {{name=containerInsights,value=enabled}}
```
Output:
