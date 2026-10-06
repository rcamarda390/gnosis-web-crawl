---
title: "ECS: Deployment Methods (cont. 26)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/ecs.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use ECS: Deployment Methods (cont. 26)."
relates_to: ["bifrost-deployment-guides-ecs", "bifrost-deployment-guides-ecs-14", "bifrost-deployment-guides-ecs-16"]
---

# ECS

> Source: https://docs.getbifrost.ai/deployment-guides/ecs.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use ECS: Deployment Methods (cont. 26).

## Deployment Methods (cont. 26)

    | Parameter | Default | Required | Description |
    | - | - | - | - |
    | `ClusterName` | `bifrost-cluster` | No | ECS cluster name (must exist) |
    | `ServiceName` | `bifrost-service` | No | ECS service name |
    | `TaskFamily` | `bifrost-task` | No | Task definition family |
    | `ImageTag` | `latest` | No | Docker image tag |
    | `LaunchType` | `FARGATE` | No | `FARGATE` or `EC2` |
    | `ContainerPort` | `8080` | No | Container port |
    | `DesiredCount` | `1` | No | Number of tasks |
    | `VpcId` | - | **Yes** | VPC ID |
    | `SubnetIds` | - | **Yes** | Comma-separated subnet IDs |
    | `SecurityGroupIds` | - | **Yes** | Comma-separated security group IDs |
    | `ConfigSecretArn` | (empty) | No | Secret/parameter ARN |
    | `ExecutionRoleArn` | (empty) | No | Task execution role ARN |
    | `TaskRoleArn` | (empty) | No | Task role ARN |
    | `TargetGroupArn` | (empty) | No | ALB target group ARN |
    | `AssignPublicIp` | `ENABLED` | No | Assign public IP to tasks |
  </Tab>
</Tabs>

## Task Execution Role

The task execution role (`ecsTaskExecutionRole`) needs the following permissions:

<Note>
  The Makefile automatically creates the CloudWatch log group `/ecs/bifrost-task`, so the execution role only needs `CreateLogStream` and `PutLogEvents` permissions, not `CreateLogGroup`.
</Note>

<Tabs>
  <Tab title="For Secrets Manager">
    ```json theme={null}
    {
      "Version": "2012-10-17",
      "Statement": [
        {
          "Effect": "Allow",
          "Action": [
            "ecr:GetAuthorizationToken",
            "ecr:BatchCheckLayerAvailability",
            "ecr:GetDownloadUrlForLayer",
            "ecr:BatchGetImage"
          ],
          "Resource": "*"
        },
        {
          "Effect": "Allow",
          "Action": [
            "logs:CreateLogStream",
            "logs:PutLogEvents"
          ],
          "Resource": "arn:aws:logs:*:*:log-group:/ecs/bifrost-task:*"
        },
        {
          "Effect": "Allow",
          "Action": [
            "secretsmanager:GetSecretValue"
          ],
          "Resource": "arn:aws:secretsmanager:us-east-1:YOUR_ACCOUNT_ID:secret:bifrost/config*"
        }
      ]
    }
    ```
  </Tab>

## Task Execution Role (cont. 1)

  <Tab title="For SSM Parameter Store">
    ```json theme={null}
    {
      "Version": "2012-10-17",
      "Statement": [
        {
          "Effect": "Allow",
          "Action": [
            "ecr:GetAuthorizationToken",
            "ecr:BatchCheckLayerAvailability",
            "ecr:GetDownloadUrlForLayer",
            "ecr:BatchGetImage"
          ],
          "Resource": "*"
        },
        {
          "Effect": "Allow",
          "Action": [
            "logs:CreateLogStream",
            "logs:PutLogEvents"
          ],
          "Resource": "arn:aws:logs:*:*:log-group:/ecs/bifrost-task:*"
        },
        {
          "Effect": "Allow",
          "Action": [
            "ssm:GetParameters",
            "ssm:GetParameter"
          ],
          "Resource": "arn:aws:ssm:us-east-1:YOUR_ACCOUNT_ID:parameter/bifrost/config"
        },
        {
          "Effect": "Allow",
          "Action": [
            "kms:Decrypt"
          ],
          "Resource": "arn:aws:kms:us-east-1:YOUR_ACCOUNT_ID:key/YOUR_KMS_KEY_ID"
        }
      ]
    }
    ```
  </Tab>
</Tabs>
