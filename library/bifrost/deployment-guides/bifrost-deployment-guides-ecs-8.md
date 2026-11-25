---
title: "ECS: Deployment Methods (cont. 14)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/ecs.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use ECS: Deployment Methods (cont. 14)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs-7.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs-9.md
---

# ECS

> Source: https://docs.getbifrost.ai/deployment-guides/ecs.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ECS: Deployment Methods (cont. 14).

## Deployment Methods (cont. 14)

> [tab] Using CloudFormation
>
> ## CloudFormation Deployment
>
> Deploy Bifrost to ECS using AWS CloudFormation for infrastructure as code management.
>
> > [!NOTE]
> >
> > The CloudFormation template is available in the repository at cloudformation/ecs-deployment.yaml.
> > You can use it directly or customize it for your needs.
> >
> > Configuration Secret Handling: When you provide ConfigSecretArn, the template automatically:
> >
> > 1. Injects the secret as an environment variable BIFROST_CONFIG into the container
> > 2. Uses a custom entrypoint that:
> >    * Silently writes the secret content to /app/data/config.json
> >    * Exits with error if secret is not set
> > 3. This ensures Bifrost can read the configuration from the expected file location
> >
> > The entrypoint does not log any config data to keep logs clean and secure.
>
> ### CloudFormation Template
>
> The template (cloudformation/ecs-deployment.yaml):
>
> ```yaml theme={null}
> AWSTemplateFormatVersion: '2010-09-09'
> Description: 'Deploy Bifrost service on ECS'
>
> Parameters:
>   ClusterName:
>     Type: String
>     Default: bifrost-cluster
>     Description: Name of the ECS cluster
>
>   ServiceName:
>     Type: String
>     Default: bifrost-service
>     Description: Name of the ECS service
>
>   TaskFamily:
>     Type: String
>     Default: bifrost-task
>     Description: Task definition family name
>
>   ImageTag:
>     Type: String
>     Default: latest
>     Description: Bifrost Docker image tag
>
>   LaunchType:
>     Type: String
>     Default: FARGATE
>     AllowedValues:
>       - FARGATE
>       - EC2
>     Description: ECS launch type
>
>   ContainerPort:
>     Type: Number
>     Default: 8080
>     Description: Container port
>
>   DesiredCount:
>     Type: Number
>     Default: 1
>     Description: Desired number of tasks
>
>   VpcId:
>     Type: AWS::EC2::VPC::Id
>     Description: VPC ID where the service will run
>
>   SubnetIds:
>     Type: List<AWS::EC2::Subnet::Id>

## Deployment Methods (cont. 15)

>     Description: Subnet IDs for the service (use public subnets for direct access)
>
>   SecurityGroupIds:
>     Type: List<AWS::EC2::SecurityGroup::Id>
>     Description: Security group IDs (must allow inbound on ContainerPort)
>
>   ConfigSecretArn:
>     Type: String
>     Default: ''
>     Description: (Optional) ARN of Secrets Manager secret or SSM parameter containing config.json
>
>   ExecutionRoleArn:
>     Type: String
>     Default: ''
>     Description: (Optional) ECS task execution role ARN (will create default if not provided)
>
>   TaskRoleArn:
>     Type: String
>     Default: ''
>     Description: (Optional) ECS task role ARN
>
>   TargetGroupArn:
>     Type: String
>     Default: ''
>     Description: (Optional) ALB target group ARN for load balancing
>
>   AssignPublicIp:
>     Type: String
>     Default: ENABLED
>     AllowedValues:
>       - ENABLED
>       - DISABLED
>     Description: Assign public IP to tasks (ENABLED for direct access without load balancer)
>
> Conditions:
>   IsFargate: !Equals [!Ref LaunchType, FARGATE]
>   HasSecret: !Not [!Equals [!Ref ConfigSecretArn, ''] ]
>   HasExecutionRole: !Not [!Equals [!Ref ExecutionRoleArn, ''] ]
>   HasTaskRole: !Not [!Equals [!Ref TaskRoleArn, ''] ]
>   HasTargetGroup: !Not [!Equals [!Ref TargetGroupArn, ''] ]
>   CreateExecutionRole: !And
>     - !Not [!Condition HasExecutionRole]
>     - !Condition IsFargate
>
> Resources:
>   # CloudWatch Log Group
>   LogGroup:
>     Type: AWS::Logs::LogGroup
>     Properties:
>       LogGroupName: !Sub '/ecs/${TaskFamily}'
>       RetentionInDays: 7
>
>   # ECS Task Execution Role (created only if not provided and using Fargate)
>   TaskExecutionRole:
>     Type: AWS::IAM::Role
>     Condition: CreateExecutionRole
>     Properties:
>       RoleName: !Sub '${ServiceName}-execution-role'
>       AssumeRolePolicyDocument:
>         Version: '2012-10-17'
>         Statement:
>           - Effect: Allow
>             Principal:
