---
title: "Amazon ECS examples using AWS CLI: list-container-instances"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECS examples using AWS CLI: list-container-instances."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-25.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-27.md
---

# Amazon ECS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECS examples using AWS CLI: list-container-instances.

## list-container-instances

<a name="ecs_ListContainerInstances_cli_topic"></a>

The following code example shows how to use list-container-instances.

AWS CLI
To list the container instances in a cluster
The following list-container-instances example lists all of the available container instances in a cluster.

```
aws ecs list-container-instances \
    --cluster {{MyCluster}}
```
Output:

```
{
    "containerInstanceArns": [
        "arn:aws:ecs:us-west-2:123456789012:container-instance/MyCluster/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "arn:aws:ecs:us-west-2:123456789012:container-instance/MyCluster/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
    ]
}
```
For more information, see [Amazon EC2 container instances for Amazon ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/create-capacity.html) in the *Amazon ECS Developer Guide*.
+  For API details, see [ListContainerInstances](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/list-container-instances.html) in *AWS CLI Command Reference*.

## list-service-deployments

<a name="ecs_ListServiceDeployments_cli_topic"></a>

The following code example shows how to use list-service-deployments.

AWS CLI
To list service deployments
The following list-service-deployments example retrieves the service deployments for the service named example-service.

```
aws ecs list-service-deployments \
    --service {{arn:aws:ecs:us-west-2:123456789012:service/example-cluster/example-service}}
```
Output:

```
{
    "serviceDeployments": [
        {
            "serviceDeploymentArn": "arn:aws:ecs:us-west-2:123456789012:service-deployment/example-cluster/example-service/ejGvqq2ilnbKT9qj0vLJe",
            "serviceArn": "arn:aws:ecs:us-west-2:123456789012:service/example-cluster/example-service",
            "clusterArn": "arn:aws:ecs:us-west-2:123456789012:cluster/example-cluster",
            "startedAt": "2024-10-31T08:03:32.510000-04:00",
            "createdAt": "2024-10-31T08:03:30.917000-04:00",
            "finishedAt": "2024-10-31T08:05:04.527000-04:00",
            "targetServiceRevisionArn": "arn:aws:ecs:us-west-2:123456789012:service-revision/example-cluster/example-service/1485800978477494678",
            "status": "SUCCESSFUL"
        }
    ]
}
```
For more information, see [View service history using Amazon ECS service deployments](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-deployment.html) in the *Amazon ECS Developer Guide*.
+  For API details, see [ListServiceDeployments](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/list-service-deployments.html) in *AWS CLI Command Reference*.

## list-services-by-namespace

<a name="ecs_ListServicesByNamespace_cli_topic"></a>

The following code example shows how to use list-services-by-namespace.

AWS CLI
To list the services in a namespace
The following list-services-by-namespace example lists all of the services configured for the specified namespace in your default Region.

```
aws ecs list-services-by-namespace \
    --namespace {{service-connect}}
```
Output:

```
{
    "serviceArns": [
        "arn:aws:ecs:us-west-2:123456789012:service/MyCluster/MyService",
        "arn:aws:ecs:us-west-2:123456789012:service/tutorial/service-connect-nginx-service"
    ]
}
```
For more information, see [Service Connect](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect.html) in the *Amazon ECS Developer Guide*.
+  For API details, see [ListServicesByNamespace](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/list-services-by-namespace.html) in *AWS CLI Command Reference*.
