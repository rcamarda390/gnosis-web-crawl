---
title: "ECS"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/ecs.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use ECS."
relates_to: ["bifrost-deployment-guides-ecs-2"]
---

# ECS

> Source: https://docs.getbifrost.ai/deployment-guides/ecs.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use ECS.

> Deploy Bifrost as a service in ECS AWS clusters

Deploy Bifrost on AWS ECS using either Makefile automation or direct AWS CLI commands. This guide covers both Fargate and EC2 launch types, with options for managing configuration secrets.

<Note>
  This guide assumes you already have:

  * An ECS cluster
  * VPC with subnets
  * Security groups configured (must allow inbound traffic on port 8080 or your container port)
  * (Optional) Application Load Balancer with target group

  **Security Group Requirements:**

  * For direct access (no load balancer): Allow inbound traffic on port 8080 (or `CONTAINER_PORT`) from your IP or `0.0.0.0/0`
  * For load balancer: Allow inbound traffic from the load balancer's security group
</Note>

<Note>
  If you use PostgreSQL for `config_store` or `logs_store`, ensure the target database is UTF8 encoded. See [PostgreSQL UTF8 Requirement](../quickstart/gateway/setting-up#postgresql-utf8-requirement).
</Note>

## Deployment Methods

Choose your preferred deployment method:

<Tabs>
  <Tab title="Using Makefile">
    ## Quick Start with Makefile

    The easiest way to deploy Bifrost to ECS is using the provided Makefile.

    <Note>
      **First-time deployment?** If you don't know your VPC ID or network configuration, run:

      ```bash theme={null}
      make list-ecs-network-resources
      ```

      This will list all available VPCs, subnets, and security groups in your AWS region.
    </Note>

## Deployment Methods (cont. 1)

    ```bash theme={null}
    # First, create your config.json file with your Bifrost configuration
    cat > /tmp/bifrost-config.json <<EOF
    {
      "config_store": {
        "enabled": true,
        "type": "postgres",
        "config": {
          "host": "your-db-host",
          "port": "5432",
          "user": "your-db-user",
          "password": "your-db-password",
          "db_name": "bifrost",
          "ssl_mode": "disable"
        }
      },
      "logs_store": {
        "enabled": true,
        "type": "postgres",
        "config": {
          "host": "your-db-host",
          "port": "5432",
          "user": "your-db-user",
          "password": "your-db-password",
          "db_name": "bifrost",
          "ssl_mode": "disable"
        }
      }
    }
    EOF

    # Deploy with VPC ID (recommended - auto-fetches all subnets)
    make deploy-ecs \
      VPC_ID='vpc-xxx' \
      SECURITY_GROUP_IDS='sg-xxx' \
      CONFIG_JSON_FILE='/tmp/bifrost-config.json'

    # Deploy with specific subnet IDs
    make deploy-ecs \
      SUBNET_IDS='subnet-xxx,subnet-yyy' \
      SECURITY_GROUP_IDS='sg-xxx' \
      CONFIG_JSON_FILE='/tmp/bifrost-config.json'

    # Deploy with EC2 launch type and SSM Parameter Store
    make deploy-ecs \
      LAUNCH_TYPE=EC2 \
      SECRET_BACKEND=ssm \
      VPC_ID='vpc-xxx' \
      SECURITY_GROUP_IDS='sg-xxx' \
      CONFIG_JSON_FILE='/tmp/bifrost-config.json'

    # Deploy with Application Load Balancer
    make deploy-ecs \
      VPC_ID='vpc-xxx' \
      SECURITY_GROUP_IDS='sg-xxx' \
      TARGET_GROUP_ARN='arn:aws:elasticloadbalancing:...' \
      CONFIG_JSON_FILE='/tmp/bifrost-config.json'

    # Deploy without configuration secret
    make deploy-ecs \
      VPC_ID='vpc-xxx' \
      SECURITY_GROUP_IDS='sg-xxx'
    ```

    ### Available Makefile Parameters
