---
title: "ECS: Deployment Methods (cont. 20)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/ecs.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use ECS: Deployment Methods (cont. 20)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs-10.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs-12.md
---

# ECS

> Source: https://docs.getbifrost.ai/deployment-guides/ecs.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ECS: Deployment Methods (cont. 20).

## Deployment Methods (cont. 20)

> > > For EC2 launch type, you must provide an existing ExecutionRoleArn as the template only auto-creates roles for Fargate.
>
> ### Update Stack
>
> To update your deployment (e.g., change image tag or configuration):
>
> ```bash theme={null}
> # Update the stack
> aws cloudformation update-stack \
>   --stack-name bifrost-ecs-stack \
>   --template-body file://cloudformation/ecs-deployment.yaml \
>   --parameters \
>     ParameterKey=VpcId,UsePreviousValue=true \
>     ParameterKey=SubnetIds,UsePreviousValue=true \
>     ParameterKey=SecurityGroupIds,UsePreviousValue=true \
>     ParameterKey=ImageTag,ParameterValue=v1.2.0 \
>   --capabilities CAPABILITY_NAMED_IAM \
>   --region us-east-1
>
> # Wait for update to complete
> aws cloudformation wait stack-update-complete \
>   --stack-name bifrost-ecs-stack \
>   --region us-east-1
> ```
>
> ### Get Service URL
>
> After deployment, get your service URL:
>
> ```bash theme={null}
> # Get the task public IP (without load balancer)
> TASK_ARN=$(aws ecs list-tasks \
>   --cluster bifrost-cluster \
>   --service-name bifrost-service \
>   --region us-east-1 \
>   --query 'taskArns[0]' \
>   --output text)
>
> ENI_ID=$(aws ecs describe-tasks \
>   --cluster bifrost-cluster \
>   --tasks $TASK_ARN \
>   --region us-east-1 \
>   --query 'tasks[0].attachments[0].details[?name==networkInterfaceId].value' \
>   --output text)
>
> PUBLIC_IP=$(aws ec2 describe-network-interfaces \
>   --network-interface-ids $ENI_ID \
>   --region us-east-1 \
>   --query 'NetworkInterfaces[0].Association.PublicIp' \
>   --output text)
>
> echo "Service URL: http://$PUBLIC_IP:8080"
> echo "Health check: http://$PUBLIC_IP:8080/health"
>
> # Test the service
> curl http://$PUBLIC_IP:8080/health
> ```
>
> ### Monitor Logs
>
> ```bash theme={null}
> # Tail logs
> aws logs tail /ecs/bifrost-task --follow --region us-east-1
>
> # View recent logs
> LOG_STREAM=$(aws logs describe-log-streams \
>   --log-group-name /ecs/bifrost-task \

## Deployment Methods (cont. 21)

>   --order-by LastEventTime \
>   --descending \
>   --max-items 1 \
>   --region us-east-1 \
>   --query 'logStreams[0].logStreamName' \
>   --output text)
>
> aws logs get-log-events \
>   --log-group-name /ecs/bifrost-task \
>   --log-stream-name $LOG_STREAM \
>   --region us-east-1
> ```
>
> ### Delete Stack
>
> To remove all resources:
>
> ```bash theme={null}
> aws cloudformation delete-stack \
>   --stack-name bifrost-ecs-stack \
>   --region us-east-1
>
> # Wait for deletion
> aws cloudformation wait stack-delete-complete \
>   --stack-name bifrost-ecs-stack \
>   --region us-east-1
> ```
>
> ### CloudFormation Parameters Reference
>
> | Parameter | Default | Required | Description |
> | - | - | - | - |
> | ClusterName | bifrost-cluster | No | ECS cluster name (must exist) |
> | ServiceName | bifrost-service | No | ECS service name |
> | TaskFamily | bifrost-task | No | Task definition family |
> | ImageTag | latest | No | Docker image tag |
> | LaunchType | FARGATE | No | FARGATE or EC2 |
> | ContainerPort | 8080 | No | Container port |
> | DesiredCount | 1 | No | Number of tasks |
> | VpcId | - | Yes | VPC ID |
> | SubnetIds | - | Yes | Comma-separated subnet IDs |
> | SecurityGroupIds | - | Yes | Comma-separated security group IDs |
> | ConfigSecretArn | (empty) | No | Secret/parameter ARN |
> | ExecutionRoleArn | (empty) | No | Task execution role ARN |
> | TaskRoleArn | (empty) | No | Task role ARN |
> | TargetGroupArn | (empty) | No | ALB target group ARN |
> | AssignPublicIp | ENABLED | No | Assign public IP to tasks |
