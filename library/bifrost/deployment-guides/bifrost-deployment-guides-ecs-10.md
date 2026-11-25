---
title: "ECS: Deployment Methods (cont. 18)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/ecs.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use ECS: Deployment Methods (cont. 18)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs-9.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs-11.md
---

# ECS

> Source: https://docs.getbifrost.ai/deployment-guides/ecs.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ECS: Deployment Methods (cont. 18).

## Deployment Methods (cont. 18)

>   TaskDefinitionArn:
>     Description: Task Definition ARN
>     Value: !Ref TaskDefinition
>     Export:
>       Name: !Sub '${AWS::StackName}-TaskDefinitionArn'
>
>   LogGroupName:
>     Description: CloudWatch Log Group
>     Value: !Ref LogGroup
>     Export:
>       Name: !Sub '${AWS::StackName}-LogGroupName'
>
>   ExecutionRoleArn:
>     Condition: CreateExecutionRole
>     Description: Created Task Execution Role ARN
>     Value: !GetAtt TaskExecutionRole.Arn
>     Export:
>       Name: !Sub '${AWS::StackName}-ExecutionRoleArn'
> ```
>
> ### Deploy with CloudFormation
>
> > [tab] Without Load Balancer
> >
> > Deploy without configuration secret:
> >
> > ```bash theme={null}
> > aws cloudformation create-stack \
> >   --stack-name bifrost-ecs-stack \
> >   --template-body file://cloudformation/ecs-deployment.yaml \
> >   --parameters \
> >     ParameterKey=VpcId,ParameterValue=vpc-xxx \
> >     ParameterKey=SubnetIds,ParameterValue="subnet-xxx\,subnet-yyy" \
> >     ParameterKey=SecurityGroupIds,ParameterValue="sg-xxx" \
> >   --capabilities CAPABILITY_NAMED_IAM \
> >   --region us-east-1
> >
> > # Wait for stack creation
> > aws cloudformation wait stack-create-complete \
> >   --stack-name bifrost-ecs-stack \
> >   --region us-east-1
> >
> > # Get service details
> > aws cloudformation describe-stacks \
> >   --stack-name bifrost-ecs-stack \
> >   --region us-east-1 \
> >   --query 'Stacks[0].Outputs'
> > ```
> >
> > Deploy with Secrets Manager:
> >
> > First, create the secret:
> >
> > ```bash theme={null}
> > aws secretsmanager create-secret \
> >   --name bifrost/config \
> >   --secret-string file://config.json \
> >   --region us-east-1
> >
> > # Get the secret ARN
> > SECRET_ARN=$(aws secretsmanager describe-secret \
> >   --secret-id bifrost/config \
> >   --region us-east-1 \
> >   --query 'ARN' \
> >   --output text)
> > ```
> >
> > Then deploy with the secret:
> >
> > ```bash theme={null}
> > aws cloudformation create-stack \

## Deployment Methods (cont. 19)

> >   --stack-name bifrost-ecs-stack \
> >   --template-body file://cloudformation/ecs-deployment.yaml \
> >   --parameters \
> >     ParameterKey=VpcId,ParameterValue=vpc-xxx \
> >     ParameterKey=SubnetIds,ParameterValue="subnet-xxx\,subnet-yyy" \
> >     ParameterKey=SecurityGroupIds,ParameterValue="sg-xxx" \
> >     ParameterKey=ConfigSecretArn,ParameterValue=$SECRET_ARN \
> >   --capabilities CAPABILITY_NAMED_IAM \
> >   --region us-east-1
> > ```
>
> > [tab] With Load Balancer
> >
> > ```bash theme={null}
> > aws cloudformation create-stack \
> >   --stack-name bifrost-ecs-stack \
> >   --template-body file://cloudformation/ecs-deployment.yaml \
> >   --parameters \
> >     ParameterKey=VpcId,ParameterValue=vpc-xxx \
> >     ParameterKey=SubnetIds,ParameterValue="subnet-xxx\,subnet-yyy" \
> >     ParameterKey=SecurityGroupIds,ParameterValue="sg-xxx" \
> >     ParameterKey=TargetGroupArn,ParameterValue=arn:aws:elasticloadbalancing:... \
> >     ParameterKey=AssignPublicIp,ParameterValue=DISABLED \
> >   --capabilities CAPABILITY_NAMED_IAM \
> >   --region us-east-1
> > ```
> >
> > > [!NOTE]
> > >
> > > When using a load balancer, you can set AssignPublicIp=DISABLED if your tasks don't need direct internet access (they'll use NAT Gateway via the load balancer).
>
> > [tab] EC2 Launch Type
> >
> > ```bash theme={null}
> > aws cloudformation create-stack \
> >   --stack-name bifrost-ecs-stack \
> >   --template-body file://cloudformation/ecs-deployment.yaml \
> >   --parameters \
> >     ParameterKey=VpcId,ParameterValue=vpc-xxx \
> >     ParameterKey=SubnetIds,ParameterValue="subnet-xxx\,subnet-yyy" \
> >     ParameterKey=SecurityGroupIds,ParameterValue="sg-xxx" \
> >     ParameterKey=LaunchType,ParameterValue=EC2 \
> >     ParameterKey=ExecutionRoleArn,ParameterValue=arn:aws:iam::ACCOUNT:role/ecsTaskExecutionRole \
> >   --capabilities CAPABILITY_NAMED_IAM \
> >   --region us-east-1
> > ```
> >
> > > [!NOTE]
> > >
