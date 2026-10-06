---
title: "ECS: Deployment Methods (cont. 4)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/ecs.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use ECS: Deployment Methods (cont. 4)."
relates_to: ["bifrost-deployment-guides-ecs", "bifrost-deployment-guides-ecs-2", "bifrost-deployment-guides-ecs-4"]
---

# ECS

> Source: https://docs.getbifrost.ai/deployment-guides/ecs.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use ECS: Deployment Methods (cont. 4).

## Deployment Methods (cont. 4)

      This approach ensures your configuration is securely stored and properly mounted as a file, which is required by Bifrost. The entrypoint does not log any config data to keep logs clean and secure.
    </Note>
  </Tab>

  <Tab title="Using AWS CLI">
    ## Deployment with AWS CLI

    Deploy Bifrost to ECS using direct AWS CLI commands. This section provides step-by-step instructions for both Fargate and EC2 launch types.

    <Tabs>
      <Tab title="Fargate">
        ### 1. Configuration Secret

        Choose between AWS Secrets Manager or SSM Parameter Store to store your Bifrost configuration.

        <Tabs>
          <Tab title="Secrets Manager">
            Create a secret containing the Bifrost configuration with Postgres backend:

## Deployment Methods (cont. 5)

            ```bash theme={null}
            # Create the configuration JSON
            cat > /tmp/bifrost-config.json <<EOF
            {
              "config_store": {
                "enabled": true,
                "type": "postgres",
                "config": {
                  "host": "your-postgres-host",
                  "port": "5432",
                  "user": "your-postgres-user",
                  "password": "your-postgres-password",
                  "db_name": "bifrost",
                  "ssl_mode": "disable"
                }
              },
              "logs_store": {
                "enabled": true,
                "type": "postgres",
                "config": {
                  "host": "your-postgres-host",
                  "port": "5432",
                  "user": "your-postgres-user",
                  "password": "your-postgres-password",
                  "db_name": "bifrost",
                  "ssl_mode": "disable"
                }
              }
            }
            EOF

            # Create the secret
            aws secretsmanager create-secret \
              --name bifrost/config \
              --secret-string file:///tmp/bifrost-config.json \
              --region us-east-1

            # Get the secret ARN (save this for later)
            aws secretsmanager describe-secret \
              --secret-id bifrost/config \
              --region us-east-1 \
              --query 'ARN' \
              --output text
            ```
          </Tab>

          <Tab title="SSM Parameter Store">
            Create a parameter containing the Bifrost configuration:
