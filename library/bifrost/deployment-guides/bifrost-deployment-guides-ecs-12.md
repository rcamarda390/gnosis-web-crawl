---
title: "ECS: Task Execution Role"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/ecs.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use ECS: Task Execution Role."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs-11.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs-13.md
---

# ECS

> Source: https://docs.getbifrost.ai/deployment-guides/ecs.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ECS: Task Execution Role.

## Task Execution Role

The task execution role (ecsTaskExecutionRole) needs the following permissions:

> [!NOTE]
>
> The Makefile automatically creates the CloudWatch log group /ecs/bifrost-task, so the execution role only needs CreateLogStream and PutLogEvents permissions, not CreateLogGroup.

> [tab] For Secrets Manager
>
> ```json theme={null}
> {
>   "Version": "2012-10-17",
>   "Statement": [
>     {
>       "Effect": "Allow",
>       "Action": [
>         "ecr:GetAuthorizationToken",
>         "ecr:BatchCheckLayerAvailability",
>         "ecr:GetDownloadUrlForLayer",
>         "ecr:BatchGetImage"
>       ],
>       "Resource": "*"
>     },
>     {
>       "Effect": "Allow",
>       "Action": [
>         "logs:CreateLogStream",
>         "logs:PutLogEvents"
>       ],
>       "Resource": "arn:aws:logs:*:*:log-group:/ecs/bifrost-task:*"
>     },
>     {
>       "Effect": "Allow",
>       "Action": [
>         "secretsmanager:GetSecretValue"
>       ],
>       "Resource": "arn:aws:secretsmanager:us-east-1:YOUR_ACCOUNT_ID:secret:bifrost/config*"
>     }
>   ]
> }
> ```

## Task Execution Role (cont. 1)

> [tab] For SSM Parameter Store
>
> ```json theme={null}
> {
>   "Version": "2012-10-17",
>   "Statement": [
>     {
>       "Effect": "Allow",
>       "Action": [
>         "ecr:GetAuthorizationToken",
>         "ecr:BatchCheckLayerAvailability",
>         "ecr:GetDownloadUrlForLayer",
>         "ecr:BatchGetImage"
>       ],
>       "Resource": "*"
>     },
>     {
>       "Effect": "Allow",
>       "Action": [
>         "logs:CreateLogStream",
>         "logs:PutLogEvents"
>       ],
>       "Resource": "arn:aws:logs:*:*:log-group:/ecs/bifrost-task:*"
>     },
>     {
>       "Effect": "Allow",
>       "Action": [
>         "ssm:GetParameters",
>         "ssm:GetParameter"
>       ],
>       "Resource": "arn:aws:ssm:us-east-1:YOUR_ACCOUNT_ID:parameter/bifrost/config"
>     },
>     {
>       "Effect": "Allow",
>       "Action": [
>         "kms:Decrypt"
>       ],
>       "Resource": "arn:aws:kms:us-east-1:YOUR_ACCOUNT_ID:key/YOUR_KMS_KEY_ID"
>     }
>   ]
> }
> ```

## Without Load Balancer

When deployed without a load balancer, the ECS task gets a public IP address. You can find it using AWS CLI:

```bash theme={null}
# Get the public IP address of your running task
aws ec2 describe-network-interfaces \
  --network-interface-ids $(aws ecs describe-tasks \
    --cluster bifrost-cluster \
    --tasks $(aws ecs list-tasks \
      --cluster bifrost-cluster \
      --service-name bifrost-service \
      --region us-east-1 \
      --query 'taskArns[0]' \
      --output text) \
    --region us-east-1 \
    --query 'tasks[0].attachments[0].details[?name==`networkInterfaceId`].value' \
    --output text) \
  --region us-east-1 \
  --query 'NetworkInterfaces[0].Association.PublicIp' \
  --output text
```

> [!WARNING]
>
> Important Notes:
>
> * The public IP changes every time the task is restarted
> * You must allow inbound traffic on port 8080 (or your CONTAINER_PORT) in your security group
> * For production, consider using an Application Load Balancer for a stable endpoint

Testing your deployment:

```bash theme={null}
# Test health endpoint (replace YOUR_PUBLIC_IP with the IP from above)
curl http://YOUR_PUBLIC_IP:8080/health

# Expected response
{"status":"ok"}
```

## With Load Balancer

If you deployed with TARGET_GROUP_ARN, your service is accessible via the load balancer's DNS name:

```bash theme={null}
# Get the load balancer DNS name (replace YOUR_TARGET_GROUP_ARN with your actual ARN)
aws elbv2 describe-load-balancers \
  --load-balancer-arns $(aws elbv2 describe-target-groups \
    --target-group-arns YOUR_TARGET_GROUP_ARN \
    --region us-east-1 \
    --query 'TargetGroups[0].LoadBalancerArns[0]' \
    --output text) \
  --region us-east-1 \
  --query 'LoadBalancers[0].DNSName' \
  --output text

# Test via load balancer (replace YOUR_ALB_DNS with the DNS from above)
curl http://YOUR_ALB_DNS/health
```

The load balancer provides:

* ✅ Stable DNS endpoint
* ✅ SSL/TLS termination (if configured)
* ✅ Health checks with automatic failover
* ✅ Multiple task load balancing
