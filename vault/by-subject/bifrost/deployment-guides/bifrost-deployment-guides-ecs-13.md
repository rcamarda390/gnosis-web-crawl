---
title: "ECS: Deployment Methods (cont. 22)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/ecs.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use ECS: Deployment Methods (cont. 22)."
relates_to: ["bifrost-deployment-guides-ecs", "bifrost-deployment-guides-ecs-12", "bifrost-deployment-guides-ecs-14"]
---

# ECS

> Source: https://docs.getbifrost.ai/deployment-guides/ecs.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use ECS: Deployment Methods (cont. 22).

## Deployment Methods (cont. 22)

    ### Deploy with CloudFormation

    <Tabs>
      <Tab title="Without Load Balancer">
        **Deploy without configuration secret:**

        ```bash theme={null}
        aws cloudformation create-stack \
          --stack-name bifrost-ecs-stack \
          --template-body file://cloudformation/ecs-deployment.yaml \
          --parameters \
            ParameterKey=VpcId,ParameterValue=vpc-xxx \
            ParameterKey=SubnetIds,ParameterValue="subnet-xxx\,subnet-yyy" \
            ParameterKey=SecurityGroupIds,ParameterValue="sg-xxx" \
          --capabilities CAPABILITY_NAMED_IAM \
          --region us-east-1

        # Wait for stack creation
        aws cloudformation wait stack-create-complete \
          --stack-name bifrost-ecs-stack \
          --region us-east-1

        # Get service details
        aws cloudformation describe-stacks \
          --stack-name bifrost-ecs-stack \
          --region us-east-1 \
          --query 'Stacks[0].Outputs'
        ```

        **Deploy with Secrets Manager:**

        First, create the secret:

        ```bash theme={null}
        aws secretsmanager create-secret \
          --name bifrost/config \
          --secret-string file://config.json \
          --region us-east-1

        # Get the secret ARN
        SECRET_ARN=$(aws secretsmanager describe-secret \
          --secret-id bifrost/config \
          --region us-east-1 \
          --query 'ARN' \
          --output text)
        ```

        Then deploy with the secret:

## Deployment Methods (cont. 23)

        ```bash theme={null}
        aws cloudformation create-stack \
          --stack-name bifrost-ecs-stack \
          --template-body file://cloudformation/ecs-deployment.yaml \
          --parameters \
            ParameterKey=VpcId,ParameterValue=vpc-xxx \
            ParameterKey=SubnetIds,ParameterValue="subnet-xxx\,subnet-yyy" \
            ParameterKey=SecurityGroupIds,ParameterValue="sg-xxx" \
            ParameterKey=ConfigSecretArn,ParameterValue=$SECRET_ARN \
          --capabilities CAPABILITY_NAMED_IAM \
          --region us-east-1
        ```
      </Tab>

      <Tab title="With Load Balancer">
        ```bash theme={null}
        aws cloudformation create-stack \
          --stack-name bifrost-ecs-stack \
          --template-body file://cloudformation/ecs-deployment.yaml \
          --parameters \
            ParameterKey=VpcId,ParameterValue=vpc-xxx \
            ParameterKey=SubnetIds,ParameterValue="subnet-xxx\,subnet-yyy" \
            ParameterKey=SecurityGroupIds,ParameterValue="sg-xxx" \
            ParameterKey=TargetGroupArn,ParameterValue=arn:aws:elasticloadbalancing:... \
            ParameterKey=AssignPublicIp,ParameterValue=DISABLED \
          --capabilities CAPABILITY_NAMED_IAM \
          --region us-east-1
        ```

        <Note>
          When using a load balancer, you can set `AssignPublicIp=DISABLED` if your tasks don't need direct internet access (they'll use NAT Gateway via the load balancer).
        </Note>
      </Tab>
