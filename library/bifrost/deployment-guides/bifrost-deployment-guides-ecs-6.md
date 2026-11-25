---
title: "ECS: Deployment Methods (cont. 10)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/ecs.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use ECS: Deployment Methods (cont. 10)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs-5.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs-7.md
---

# ECS

> Source: https://docs.getbifrost.ai/deployment-guides/ecs.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ECS: Deployment Methods (cont. 10).

## Deployment Methods (cont. 10)

> > >     "enabled": true,
> > >     "type": "postgres",
> > >     "config": {
> > >       "host": "your-postgres-host",
> > >       "port": "5432",
> > >       "user": "your-postgres-user",
> > >       "password": "your-postgres-password",
> > >       "db_name": "bifrost",
> > >       "ssl_mode": "disable"
> > >     }
> > >   },
> > >   "logs_store": {
> > >     "enabled": true,
> > >     "type": "postgres",
> > >     "config": {
> > >       "host": "your-postgres-host",
> > >       "port": "5432",
> > >       "user": "your-postgres-user",
> > >       "password": "your-postgres-password",
> > >       "db_name": "bifrost",
> > >       "ssl_mode": "disable"
> > >     }
> > >   }
> > > }
> > > EOF
> > >
> > > # Create the parameter
> > > aws ssm put-parameter \
> > >   --name /bifrost/config \
> > >   --value file:///tmp/bifrost-config.json \
> > >   --type SecureString \
> > >   --region us-east-1
> > >
> > > # Get the parameter ARN (save this for later)
> > > aws ssm get-parameter \
> > >   --name /bifrost/config \
> > >   --region us-east-1 \
> > >   --query 'Parameter.ARN' \
> > >   --output text
> > > ```
> >
> > > [!NOTE]
> > >
> > > Important: The task definitions below include a custom entryPoint and command that:
> > >
> > > 1. Reads the BIFROST_CONFIG environment variable (injected from the secret)
> > > 2. Silently writes it to /app/data/config.json (where Bifrost expects the configuration file)
> > > 3. Exits with error if BIFROST_CONFIG is not set
> > > 4. Then starts the Bifrost application
> > >
> > > This is necessary because ECS injects secrets as environment variables, but Bifrost reads configuration from a file. The entrypoint does not log any config data to keep logs clean and secure.
> >
> > ### 2. Task Definition
> >
> > Create a task definition for EC2 launch type with the configuration secret injected:
> >
> > > [tab] With Secrets Manager
> > >
> > > ```bash theme={null}
> > > # Create task definition JSON

## Deployment Methods (cont. 11)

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
> > >           "valueFrom": "arn:aws:secretsmanager:us-east-1:YOUR_ACCOUNT_ID:secret:bifrost/config"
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
> > > > For EC2 launch type:
> > > >
