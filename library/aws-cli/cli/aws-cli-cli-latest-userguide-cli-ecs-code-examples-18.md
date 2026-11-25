---
title: "Amazon ECS examples using AWS CLI: describe-service-deployments (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECS examples using AWS CLI: describe-service-deployments (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-17.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-19.md
---

# Amazon ECS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECS examples using AWS CLI: describe-service-deployments (cont. 1).

## describe-service-deployments (cont. 1)

```
{
    "serviceDeployments": [
        {
            "serviceDeploymentArn": "arn:aws:ecs:us-west-2:123456789012:service-deployment/example-cluster/example-service/ejGvqq2ilnbKT9qj0vLJe",
            "serviceArn": "arn:aws:ecs:us-west-2:123456789012:service/example-cluster/example-service",
            "clusterArn": "arn:aws:ecs:us-west-2:123456789012:cluster/example-cluster",
            "createdAt": "2024-10-31T08:03:30.917000-04:00",
            "startedAt": "2024-10-31T08:03:32.510000-04:00",
            "finishedAt": "2024-10-31T08:05:04.527000-04:00",
            "updatedAt": "2024-10-31T08:05:04.527000-04:00",
            "sourceServiceRevisions": [],
            "targetServiceRevision": {
                "arn": "arn:aws:ecs:us-west-2:123456789012:service-revision/example-cluster/example-service/1485800978477494678",
                "requestedTaskCount": 1,
                "runningTaskCount": 1,
                "pendingTaskCount": 0
            },
            "status": "SUCCESSFUL",
            "deploymentConfiguration": {
                "deploymentCircuitBreaker": {
                    "enable": true,
                    "rollback": true
                },
                "maximumPercent": 200,
                "minimumHealthyPercent": 100,
                "alarms": {
                    "alarmNames": [],
                    "rollback": false,
                    "enable": false
                }
            },
            "deploymentCircuitBreaker": {
                "status": "MONITORING_COMPLETE",
                "failureCount": 0,
                "threshold": 3
            },
            "alarms": {
                "status": "DISABLED"
            }
        }
    ],
    "failures": []
}
```
For more information, see [View service history using Amazon ECS service deployments](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-deployment.html) in the *Amazon ECS Developer Guide*.

## describe-service-deployments (cont. 2)

+  For API details, see [DescribeServiceDeployments](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/describe-service-deployments.html) in *AWS CLI Command Reference*.

## describe-service-revisions

<a name="ecs_DescribeServiceRevisions_cli_topic"></a>

The following code example shows how to use describe-service-revisions.

AWS CLI
To describe service revision details
The following describe-service-revisions example returns the service revision details for the service revision with the ARN arn:aws:ecs:us-west-2:123456789012:service-revision/example-cluster/example-service/1485800978477494678.

```
aws ecs describe-service-revisions \
    --service-revision-arns {{arn:aws:ecs:us-west-2:123456789012:service-revision/example-cluster/example-service/1485800978477494678}}
```
Output:
