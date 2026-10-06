---
title: "ECS: Deployment Methods (cont. 19)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/ecs.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use ECS: Deployment Methods (cont. 19)."
relates_to: ["bifrost-deployment-guides-ecs", "bifrost-deployment-guides-ecs-10", "bifrost-deployment-guides-ecs-12"]
---

# ECS

> Source: https://docs.getbifrost.ai/deployment-guides/ecs.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use ECS: Deployment Methods (cont. 19).

## Deployment Methods (cont. 19)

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
              --launch-type EC2 \
              --network-configuration "awsvpcConfiguration={subnets=[subnet-xxx,subnet-yyy],securityGroups=[sg-xxx]}" \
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
              --launch-type EC2 \
              --network-configuration "awsvpcConfiguration={subnets=[subnet-xxx,subnet-yyy],securityGroups=[sg-xxx]}" \
              --load-balancers "targetGroupArn=arn:aws:elasticloadbalancing:us-east-1:YOUR_ACCOUNT_ID:targetgroup/bifrost-tg/xxx,containerName=bifrost,containerPort=8080" \
              --health-check-grace-period-seconds 60 \
              --region us-east-1
            ```
          </Tab>
        </Tabs>

        ### 4. Update Service

        To deploy a new version or force a redeployment:

        ```bash theme={null}
        aws ecs update-service \
          --cluster bifrost-cluster \
          --service bifrost-service \
          --force-new-deployment \
          --region us-east-1
        ```
      </Tab>
    </Tabs>
  </Tab>

  <Tab title="Using CloudFormation">
    ## CloudFormation Deployment

    Deploy Bifrost to ECS using AWS CloudFormation for infrastructure as code management.

## Deployment Methods (cont. 20)

    <Note>
      The CloudFormation template is available in the repository at `cloudformation/ecs-deployment.yaml`.
      You can use it directly or customize it for your needs.

      **Configuration Secret Handling**: When you provide `ConfigSecretArn`, the template automatically:

      1. Injects the secret as an environment variable `BIFROST_CONFIG` into the container
      2. Uses a custom entrypoint that:
         * Silently writes the secret content to `/app/data/config.json`
         * Exits with error if secret is not set
      3. This ensures Bifrost can read the configuration from the expected file location

      The entrypoint does not log any config data to keep logs clean and secure.
    </Note>

    ### CloudFormation Template

    The template (`cloudformation/ecs-deployment.yaml`):
