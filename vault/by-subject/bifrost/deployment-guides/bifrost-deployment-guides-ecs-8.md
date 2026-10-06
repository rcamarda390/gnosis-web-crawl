---
title: "ECS: Deployment Methods (cont. 13)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/ecs.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use ECS: Deployment Methods (cont. 13)."
relates_to: ["bifrost-deployment-guides-ecs", "bifrost-deployment-guides-ecs-7", "bifrost-deployment-guides-ecs-9"]
---

# ECS

> Source: https://docs.getbifrost.ai/deployment-guides/ecs.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use ECS: Deployment Methods (cont. 13).

## Deployment Methods (cont. 13)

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

## Deployment Methods (cont. 14)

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

            # Create the parameter
            aws ssm put-parameter \
              --name /bifrost/config \
              --value file:///tmp/bifrost-config.json \
              --type SecureString \
              --region us-east-1

            # Get the parameter ARN (save this for later)
            aws ssm get-parameter \
              --name /bifrost/config \
              --region us-east-1 \
              --query 'Parameter.ARN' \
              --output text
            ```
          </Tab>
        </Tabs>

        <Note>
          **Important**: The task definitions below include a custom `entryPoint` and `command` that:

          1. Reads the `BIFROST_CONFIG` environment variable (injected from the secret)
          2. Silently writes it to `/app/data/config.json` (where Bifrost expects the configuration file)
          3. Exits with error if `BIFROST_CONFIG` is not set
          4. Then starts the Bifrost application

## Deployment Methods (cont. 15)

          This is necessary because ECS injects secrets as environment variables, but Bifrost reads configuration from a file. The entrypoint does not log any config data to keep logs clean and secure.
        </Note>

        ### 2. Task Definition

        Create a task definition for EC2 launch type with the configuration secret injected:
