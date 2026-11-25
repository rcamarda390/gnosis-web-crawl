---
title: "ECS: Deployment Methods (cont. 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/ecs.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use ECS: Deployment Methods (cont. 2)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs-3.md
---

# ECS

> Source: https://docs.getbifrost.ai/deployment-guides/ecs.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ECS: Deployment Methods (cont. 2).

## Deployment Methods (cont. 2)

> # Deploy without configuration secret
> make deploy-ecs \
>   VPC_ID='vpc-xxx' \
>   SECURITY_GROUP_IDS='sg-xxx'
> ```
>
> ### Available Makefile Parameters
>
> | Parameter | Default | Description |
> | - | - | - |
> | ECS_CLUSTER_NAME | bifrost-cluster | Name of the ECS cluster |
> | ECS_SERVICE_NAME | bifrost-service | Name of the ECS service |
> | ECS_TASK_FAMILY | bifrost-task | Task definition family name |
> | IMAGE_TAG | latest | Bifrost Docker image tag |
> | LAUNCH_TYPE | FARGATE | Launch type: FARGATE or EC2 |
> | SECRET_BACKEND | secretsmanager | Secret storage: secretsmanager or ssm |
> | AWS_REGION | us-east-1 | AWS region |
> | VPC_ID | (optional\*) | VPC ID (auto-fetches all subnets in VPC) |
> | SUBNET_IDS | (optional\*) | Comma-separated subnet IDs (if VPC\_ID not provided) |
> | SECURITY_GROUP_IDS | (required) | Comma-separated security group IDs |
> | TARGET_GROUP_ARN | (optional) | ALB target group ARN |
> | CONTAINER_PORT | 8080 | Container port |
> | SECRET_NAME | bifrost/config | Secret/parameter name |
> | CONFIG_JSON_FILE | (optional) | Path to config.json file |
> | SECRET_ARN | (optional) | Existing secret ARN (skip auto-lookup) |
> | EXECUTION_ROLE_ARN | (optional) | ECS task execution role ARN |
> | TASK_ROLE_ARN | (optional) | ECS task role ARN |
>
> > [!NOTE]
> >
> > Network Configuration (\*):\
> > You must provide either VPC_ID OR SUBNET_IDS:
> >
> > * VPC\_ID (recommended): Automatically fetches all subnets in the VPC. Simpler and works across all availability zones.
> > * SUBNET\_IDS: Specify exact subnet IDs if you want fine-grained control over subnet placement.
>
> ### Makefile Targets
>
> * list-ecs-network-resources: List available VPCs, subnets and security groups in your AWS region (helpful for first deployment)
>
> * deploy-ecs: Complete deployment (creates secret if CONFIG\_JSON\_FILE provided, registers task definition, creates service, waits for stabilization, and shows deployment status)
>

## Deployment Methods (cont. 3)

> * create-ecs-secret: Create/update configuration secret (requires CONFIG\_JSON\_FILE parameter)
>
> * register-ecs-task-definition: Register new task definition (with or without secret)
>
> * create-ecs-service: Create or update ECS service
>
> * update-ecs-service: Force new deployment
>
> * tail-ecs-logs: Continuously tail CloudWatch logs in real-time (Ctrl+C to exit)
>
> * ecs-status: Show current service status, running tasks, and recent logs
>
> * get-ecs-url: Get the public URL/IP to access the service (works with or without load balancer)
>
> * cleanup-ecs: Remove service and deregister task definitions
>
> > [!NOTE]
> >
> > CONFIG\_JSON\_FILE Parameter: This is optional. If provided, the Makefile will create a secret in AWS Secrets Manager or SSM Parameter Store and mount it in the ECS task. If omitted, the task will be deployed without a secret, and you can use other configuration methods (environment variables, mounted volumes, etc.).
> >
> > How Configuration Secrets Work: When CONFIG_JSON_FILE is provided, the deployment:
> >
> > 1. Stores your config.json in AWS Secrets Manager or SSM Parameter Store
> > 2. Injects the secret as an environment variable BIFROST_CONFIG into the container
> > 3. Uses a custom entrypoint that:
> >    * Silently writes the secret content to /app/data/config.json
> >    * Exits with error only if BIFROST_CONFIG is not set
> >    * Then starts Bifrost normally
> > 4. Bifrost reads the configuration from the file at startup
> >
> > This approach ensures your configuration is securely stored and properly mounted as a file, which is required by Bifrost. The entrypoint does not log any config data to keep logs clean and secure.
