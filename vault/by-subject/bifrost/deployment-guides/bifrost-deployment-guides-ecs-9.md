---
title: "ECS: Deployment Methods (cont. 16)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/ecs.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use ECS: Deployment Methods (cont. 16)."
relates_to: ["bifrost-deployment-guides-ecs", "bifrost-deployment-guides-ecs-8", "bifrost-deployment-guides-ecs-10"]
---

# ECS

> Source: https://docs.getbifrost.ai/deployment-guides/ecs.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use ECS: Deployment Methods (cont. 16).

## Deployment Methods (cont. 16)

        <Tabs>
          <Tab title="With Secrets Manager">
            ```bash theme={null}
            # Create task definition JSON
            cat > /tmp/bifrost-task-definition.json <<EOF
            {
              "family": "bifrost-task",
              "networkMode": "awsvpc",
              "requiresCompatibilities": ["EC2"],
              "executionRoleArn": "arn:aws:iam::YOUR_ACCOUNT_ID:role/ecsTaskExecutionRole",
              "containerDefinitions": [
                {
                  "name": "bifrost",
                  "image": "maximhq/bifrost:latest",
                  "cpu": 256,
                  "memory": 512,
                  "essential": true,
                  "entryPoint": ["/bin/sh", "-c"],
                  "command": ["if [ -n \"$BIFROST_CONFIG\" ]; then echo \"$BIFROST_CONFIG\" > /app/data/config.json; else echo \"ERROR: BIFROST_CONFIG not set\" >&2 && exit 1; fi && exec /app/docker-entrypoint.sh /app/main"],
                  "portMappings": [
                    {
                      "containerPort": 8080,
                      "protocol": "tcp"
                    }
                  ],
                  "secrets": [
                    {
                      "name": "BIFROST_CONFIG",
                      "valueFrom": "arn:aws:secretsmanager:us-east-1:YOUR_ACCOUNT_ID:secret:bifrost/config"
                    }
                  ],
                  "healthCheck": {
                    "command": ["CMD-SHELL", "wget --no-verbose --tries=1 --spider http://localhost:8080/health || exit 1"],
                    "interval": 30,
                    "timeout": 5,
                    "retries": 3,
                    "startPeriod": 60
                  },
                  "logConfiguration": {
                    "logDriver": "awslogs",
                    "options": {
                      "awslogs-group": "/ecs/bifrost-task",
                      "awslogs-region": "us-east-1",
                      "awslogs-stream-prefix": "bifrost",
                      "awslogs-create-group": "true"
                    }
                  }
                }
              ]
            }
            EOF

            # Register the task definition
            aws ecs register-task-definition \
              --cli-input-json file:///tmp/bifrost-task-definition.json \
              --region us-east-1
            ```

## Deployment Methods (cont. 17)

            <Note>
              For EC2 launch type:

              * CPU and memory are specified at the container level
              * Ensure your EC2 instances have sufficient resources
              * The ECS agent must be running on the instances
            </Note>
          </Tab>
