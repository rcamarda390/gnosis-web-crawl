---
title: "ECS: Deployment Methods (cont. 12)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/ecs.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use ECS: Deployment Methods (cont. 12)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs-6.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs-8.md
---

# ECS

> Source: https://docs.getbifrost.ai/deployment-guides/ecs.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ECS: Deployment Methods (cont. 12).

## Deployment Methods (cont. 12)

> > > > * CPU and memory are specified at the container level
> > > > * Ensure your EC2 instances have sufficient resources
> > > > * The ECS agent must be running on the instances
> >
> > > [tab] With SSM Parameter Store
> > >
> > > ```bash theme={null}
> > > # Create task definition JSON
> > > cat > /tmp/bifrost-task-definition.json <<EOF
> > > {
> > >   "family": "bifrost-task",
> > >   "networkMode": "awsvpc",
> > >   "requiresCompatibilities": ["EC2"],
> > >   "executionRoleArn": "arn:aws:iam::YOUR_ACCOUNT_ID:role/ecsTaskExecutionRole",
> > >   "containerDefinitions": [
> > >     {
> > >       "name": "bifrost",
> > >       "image": "maximhq/bifrost:latest",
> > >       "cpu": 256,
> > >       "memory": 512,
> > >       "essential": true,
> > >       "entryPoint": ["/bin/sh", "-c"],
> > >       "command": ["if [ -n \"$BIFROST_CONFIG\" ]; then echo \"$BIFROST_CONFIG\" > /app/data/config.json; else echo \"ERROR: BIFROST_CONFIG not set\" >&2 && exit 1; fi && exec /app/docker-entrypoint.sh /app/main"],
> > >       "portMappings": [
> > >         {
> > >           "containerPort": 8080,
> > >           "protocol": "tcp"
> > >         }
> > >       ],
> > >       "secrets": [
> > >         {
> > >           "name": "BIFROST_CONFIG",
> > >           "valueFrom": "arn:aws:ssm:us-east-1:YOUR_ACCOUNT_ID:parameter/bifrost/config"
> > >         }
> > >       ],
> > >       "healthCheck": {
> > >         "command": ["CMD-SHELL", "wget --no-verbose --tries=1 --spider http://localhost:8080/health || exit 1"],
> > >         "interval": 30,
> > >         "timeout": 5,
> > >         "retries": 3,
> > >         "startPeriod": 60
> > >       },
> > >       "logConfiguration": {
> > >         "logDriver": "awslogs",
> > >         "options": {
> > >           "awslogs-group": "/ecs/bifrost-task",
> > >           "awslogs-region": "us-east-1",
> > >           "awslogs-stream-prefix": "bifrost",
> > >           "awslogs-create-group": "true"
> > >         }
> > >       }
> > >     }

## Deployment Methods (cont. 13)

> > >   ]
> > > }
> > > EOF
> > >
> > > # Register the task definition
> > > aws ecs register-task-definition \
> > >   --cli-input-json file:///tmp/bifrost-task-definition.json \
> > >   --region us-east-1
> > > ```
> >
> > ### 3. Create ECS Service
> >
> > > [tab] Without Load Balancer
> > >
> > > ```bash theme={null}
> > > aws ecs create-service \
> > >   --cluster bifrost-cluster \
> > >   --service-name bifrost-service \
> > >   --task-definition bifrost-task \
> > >   --desired-count 1 \
> > >   --launch-type EC2 \
> > >   --network-configuration "awsvpcConfiguration={subnets=[subnet-xxx,subnet-yyy],securityGroups=[sg-xxx]}" \
> > >   --region us-east-1
> > > ```
> >
> > > [tab] With Application Load Balancer
> > >
> > > ```bash theme={null}
> > > aws ecs create-service \
> > >   --cluster bifrost-cluster \
> > >   --service-name bifrost-service \
> > >   --task-definition bifrost-task \
> > >   --desired-count 1 \
> > >   --launch-type EC2 \
> > >   --network-configuration "awsvpcConfiguration={subnets=[subnet-xxx,subnet-yyy],securityGroups=[sg-xxx]}" \
> > >   --load-balancers "targetGroupArn=arn:aws:elasticloadbalancing:us-east-1:YOUR_ACCOUNT_ID:targetgroup/bifrost-tg/xxx,containerName=bifrost,containerPort=8080" \
> > >   --health-check-grace-period-seconds 60 \
> > >   --region us-east-1
> > > ```
> >
> > ### 4. Update Service
> >
> > To deploy a new version or force a redeployment:
> >
> > ```bash theme={null}
> > aws ecs update-service \
> >   --cluster bifrost-cluster \
> >   --service bifrost-service \
> >   --force-new-deployment \
> >   --region us-east-1
> > ```
