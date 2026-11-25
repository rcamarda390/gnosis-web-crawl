---
title: "ECS: Deployment Methods (cont. 6)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/ecs.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use ECS: Deployment Methods (cont. 6)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs-3.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs-5.md
---

# ECS

> Source: https://docs.getbifrost.ai/deployment-guides/ecs.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ECS: Deployment Methods (cont. 6).

## Deployment Methods (cont. 6)

> > > cat > /tmp/bifrost-task-definition.json <<EOF
> > > {
> > >   "family": "bifrost-task",
> > >   "networkMode": "awsvpc",
> > >   "requiresCompatibilities": ["FARGATE"],
> > >   "cpu": "512",
> > >   "memory": "1024",
> > >   "executionRoleArn": "arn:aws:iam::YOUR_ACCOUNT_ID:role/ecsTaskExecutionRole",
> > >   "containerDefinitions": [
> > >     {
> > >       "name": "bifrost",
> > >       "image": "maximhq/bifrost:latest",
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
> > >           "valueFrom": "arn:aws:secretsmanager:us-east-1:YOUR_ACCOUNT_ID:secret:bifrost/config"
> > >         }
> > >       ],
> > >       "healthCheck": {
> > >         "command": ["CMD-SHELL", "wget --no-verbose --tries=1 -O /dev/null http://127.0.0.1:8080/health || exit 1"],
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
> > >   ]
> > > }
> > > EOF
> > >
> > > # Register the task definition
> > > aws ecs register-task-definition \
> > >   --cli-input-json file:///tmp/bifrost-task-definition.json \
> > >   --region us-east-1
> > > ```
> > >
> > > > [!NOTE]
> > > >

## Deployment Methods (cont. 7)

> > > > The executionRoleArn must have permissions to:
> > > >
> > > > * Pull images from Docker Hub
> > > > * Read secrets from Secrets Manager
> > > > * Create CloudWatch log groups and streams
> >
> > > [tab] With SSM Parameter Store
> > >
> > > ```bash theme={null}
> > > # Create task definition JSON
> > > cat > /tmp/bifrost-task-definition.json <<EOF
> > > {
> > >   "family": "bifrost-task",
> > >   "networkMode": "awsvpc",
> > >   "requiresCompatibilities": ["FARGATE"],
> > >   "cpu": "512",
> > >   "memory": "1024",
> > >   "executionRoleArn": "arn:aws:iam::YOUR_ACCOUNT_ID:role/ecsTaskExecutionRole",
> > >   "containerDefinitions": [
> > >     {
> > >       "name": "bifrost",
> > >       "image": "maximhq/bifrost:latest",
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
