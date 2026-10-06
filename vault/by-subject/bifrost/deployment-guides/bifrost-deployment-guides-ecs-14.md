---
title: "ECS: Deployment Methods (cont. 24)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/ecs.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use ECS: Deployment Methods (cont. 24)."
relates_to: ["bifrost-deployment-guides-ecs", "bifrost-deployment-guides-ecs-13", "bifrost-deployment-guides-ecs-15"]
---

# ECS

> Source: https://docs.getbifrost.ai/deployment-guides/ecs.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use ECS: Deployment Methods (cont. 24).

## Deployment Methods (cont. 24)

      <Tab title="EC2 Launch Type">
        ```bash theme={null}
        aws cloudformation create-stack \
          --stack-name bifrost-ecs-stack \
          --template-body file://cloudformation/ecs-deployment.yaml \
          --parameters \
            ParameterKey=VpcId,ParameterValue=vpc-xxx \
            ParameterKey=SubnetIds,ParameterValue="subnet-xxx\,subnet-yyy" \
            ParameterKey=SecurityGroupIds,ParameterValue="sg-xxx" \
            ParameterKey=LaunchType,ParameterValue=EC2 \
            ParameterKey=ExecutionRoleArn,ParameterValue=arn:aws:iam::ACCOUNT:role/ecsTaskExecutionRole \
          --capabilities CAPABILITY_NAMED_IAM \
          --region us-east-1
        ```

        <Note>
          For EC2 launch type, you must provide an existing `ExecutionRoleArn` as the template only auto-creates roles for Fargate.
        </Note>
      </Tab>
    </Tabs>

    ### Update Stack

    To update your deployment (e.g., change image tag or configuration):

    ```bash theme={null}
    # Update the stack
    aws cloudformation update-stack \
      --stack-name bifrost-ecs-stack \
      --template-body file://cloudformation/ecs-deployment.yaml \
      --parameters \
        ParameterKey=VpcId,UsePreviousValue=true \
        ParameterKey=SubnetIds,UsePreviousValue=true \
        ParameterKey=SecurityGroupIds,UsePreviousValue=true \
        ParameterKey=ImageTag,ParameterValue=v1.2.0 \
      --capabilities CAPABILITY_NAMED_IAM \
      --region us-east-1

    # Wait for update to complete
    aws cloudformation wait stack-update-complete \
      --stack-name bifrost-ecs-stack \
      --region us-east-1
    ```

    ### Get Service URL

    After deployment, get your service URL:

## Deployment Methods (cont. 25)

    ```bash theme={null}
    # Get the task public IP (without load balancer)
    TASK_ARN=$(aws ecs list-tasks \
      --cluster bifrost-cluster \
      --service-name bifrost-service \
      --region us-east-1 \
      --query 'taskArns[0]' \
      --output text)

    ENI_ID=$(aws ecs describe-tasks \
      --cluster bifrost-cluster \
      --tasks $TASK_ARN \
      --region us-east-1 \
      --query 'tasks[0].attachments[0].details[?name==`networkInterfaceId`].value' \
      --output text)

    PUBLIC_IP=$(aws ec2 describe-network-interfaces \
      --network-interface-ids $ENI_ID \
      --region us-east-1 \
      --query 'NetworkInterfaces[0].Association.PublicIp' \
      --output text)

    echo "Service URL: http://$PUBLIC_IP:8080"
    echo "Health check: http://$PUBLIC_IP:8080/health"

    # Test the service
    curl http://$PUBLIC_IP:8080/health
    ```

    ### Monitor Logs

    ```bash theme={null}
    # Tail logs
    aws logs tail /ecs/bifrost-task --follow --region us-east-1

    # View recent logs
    LOG_STREAM=$(aws logs describe-log-streams \
      --log-group-name /ecs/bifrost-task \
      --order-by LastEventTime \
      --descending \
      --max-items 1 \
      --region us-east-1 \
      --query 'logStreams[0].logStreamName' \
      --output text)

    aws logs get-log-events \
      --log-group-name /ecs/bifrost-task \
      --log-stream-name $LOG_STREAM \
      --region us-east-1
    ```

    ### Delete Stack

    To remove all resources:

    ```bash theme={null}
    aws cloudformation delete-stack \
      --stack-name bifrost-ecs-stack \
      --region us-east-1

    # Wait for deletion
    aws cloudformation wait stack-delete-complete \
      --stack-name bifrost-ecs-stack \
      --region us-east-1
    ```

    ### CloudFormation Parameters Reference
