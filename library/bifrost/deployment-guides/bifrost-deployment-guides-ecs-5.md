---
title: "ECS: Deployment Methods (cont. 8)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/ecs.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use ECS: Deployment Methods (cont. 8)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs-4.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs-6.md
---

# ECS

> Source: https://docs.getbifrost.ai/deployment-guides/ecs.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ECS: Deployment Methods (cont. 8).

## Deployment Methods (cont. 8)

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
> > > > The executionRoleArn must have permissions to:
> > > >
> > > > * Pull images from Docker Hub
> > > > * Read parameters from SSM Parameter Store
> > > > * Create CloudWatch log groups and streams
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
> > >   --launch-type FARGATE \
> > >   --network-configuration "awsvpcConfiguration={subnets=[subnet-xxx,subnet-yyy],securityGroups=[sg-xxx],assignPublicIp=ENABLED}" \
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
> > >   --launch-type FARGATE \
> > >   --network-configuration "awsvpcConfiguration={subnets=[subnet-xxx,subnet-yyy],securityGroups=[sg-xxx],assignPublicIp=ENABLED}" \
> > >   --load-balancers "targetGroupArn=arn:aws:elasticloadbalancing:us-east-1:YOUR_ACCOUNT_ID:targetgroup/bifrost-tg/xxx,containerName=bifrost,containerPort=8080" \
> > >   --health-check-grace-period-seconds 60 \
> > >   --region us-east-1
> > > ```
> > >
> > > > [!NOTE]
> > > >
> > > > When using an ALB:
> > > >
> > > > * The security group must allow traffic from the ALB
> > > > * The target group health check should point to /health
> > > > * Set an appropriate health check grace period (60+ seconds)
> >
> > ### 4. Update Service
> >
> > To deploy a new version or force a redeployment:
> >

## Deployment Methods (cont. 9)

> > ```bash theme={null}
> > aws ecs update-service \
> >   --cluster bifrost-cluster \
> >   --service bifrost-service \
> >   --force-new-deployment \
> >   --region us-east-1
> > ```
>
> > [tab] EC2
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
