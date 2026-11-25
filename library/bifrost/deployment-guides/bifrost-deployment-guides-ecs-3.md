---
title: "ECS: Deployment Methods (cont. 4)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/ecs.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use ECS: Deployment Methods (cont. 4)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs-4.md
---

# ECS

> Source: https://docs.getbifrost.ai/deployment-guides/ecs.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ECS: Deployment Methods (cont. 4).

## Deployment Methods (cont. 4)

> [tab] Using AWS CLI
>
> ## Deployment with AWS CLI
>
> Deploy Bifrost to ECS using direct AWS CLI commands. This section provides step-by-step instructions for both Fargate and EC2 launch types.
>
> > [tab] Fargate
> >
> > ### 1. Configuration Secret
> >
> > Choose between AWS Secrets Manager or SSM Parameter Store to store your Bifrost configuration.
> >
> > > [tab] Secrets Manager
> > >
> > > Create a secret containing the Bifrost configuration with Postgres backend:
> > >
> > > ```bash theme={null}
> > > # Create the configuration JSON
> > > cat > /tmp/bifrost-config.json <<EOF
> > > {
> > >   "config_store": {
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
> > > # Create the secret
> > > aws secretsmanager create-secret \
> > >   --name bifrost/config \
> > >   --secret-string file:///tmp/bifrost-config.json \
> > >   --region us-east-1
> > >
> > > # Get the secret ARN (save this for later)
> > > aws secretsmanager describe-secret \
> > >   --secret-id bifrost/config \
> > >   --region us-east-1 \
> > >   --query 'ARN' \
> > >   --output text
> > > ```
> >
> > > [tab] SSM Parameter Store
> > >
> > > Create a parameter containing the Bifrost configuration:
> > >
> > > ```bash theme={null}
> > > # Create the configuration JSON
> > > cat > /tmp/bifrost-config.json <<EOF
> > > {
> > >   "config_store": {

## Deployment Methods (cont. 5)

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
> > Create a task definition for Fargate with the configuration secret injected:
> >
> > > [tab] With Secrets Manager
> > >
> > > ```bash theme={null}
> > > # Create task definition JSON
