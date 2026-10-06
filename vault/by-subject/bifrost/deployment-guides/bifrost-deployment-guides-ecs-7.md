---
title: "ECS: Deployment Methods (cont. 11)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/ecs.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use ECS: Deployment Methods (cont. 11)."
relates_to: ["bifrost-deployment-guides-ecs", "bifrost-deployment-guides-ecs-6", "bifrost-deployment-guides-ecs-8"]
---

# ECS

> Source: https://docs.getbifrost.ai/deployment-guides/ecs.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use ECS: Deployment Methods (cont. 11).

## Deployment Methods (cont. 11)

            <Note>
              The `executionRoleArn` must have permissions to:

              * Pull images from Docker Hub
              * Read parameters from SSM Parameter Store
              * Create CloudWatch log groups and streams
            </Note>
          </Tab>
        </Tabs>

        ### 3. Create ECS Service

        <Tabs>
          <Tab title="Without Load Balancer">
            ```bash theme={null}
            aws ecs create-service \
              --cluster bifrost-cluster \
              --service-name bifrost-service \
              --task-definition bifrost-task \
              --desired-count 1 \
              --launch-type FARGATE \
              --network-configuration "awsvpcConfiguration={subnets=[subnet-xxx,subnet-yyy],securityGroups=[sg-xxx],assignPublicIp=ENABLED}" \
              --region us-east-1
            ```
          </Tab>

          <Tab title="With Application Load Balancer">
            ```bash theme={null}
            aws ecs create-service \
              --cluster bifrost-cluster \
              --service-name bifrost-service \
              --task-definition bifrost-task \
              --desired-count 1 \
              --launch-type FARGATE \
              --network-configuration "awsvpcConfiguration={subnets=[subnet-xxx,subnet-yyy],securityGroups=[sg-xxx],assignPublicIp=ENABLED}" \
              --load-balancers "targetGroupArn=arn:aws:elasticloadbalancing:us-east-1:YOUR_ACCOUNT_ID:targetgroup/bifrost-tg/xxx,containerName=bifrost,containerPort=8080" \
              --health-check-grace-period-seconds 60 \
              --region us-east-1
            ```

            <Note>
              When using an ALB:

              * The security group must allow traffic from the ALB
              * The target group health check should point to `/health`
              * Set an appropriate health check grace period (60+ seconds)
            </Note>
          </Tab>
        </Tabs>

        ### 4. Update Service

## Deployment Methods (cont. 12)

        To deploy a new version or force a redeployment:

        ```bash theme={null}
        aws ecs update-service \
          --cluster bifrost-cluster \
          --service bifrost-service \
          --force-new-deployment \
          --region us-east-1
        ```
      </Tab>

      <Tab title="EC2">
        ### 1. Configuration Secret

        Choose between AWS Secrets Manager or SSM Parameter Store to store your Bifrost configuration.

        <Tabs>
          <Tab title="Secrets Manager">
            Create a secret containing the Bifrost configuration with Postgres backend:
