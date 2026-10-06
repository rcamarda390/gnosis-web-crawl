---
title: "ECS: Deployment Methods (cont. 21)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/ecs.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use ECS: Deployment Methods (cont. 21)."
relates_to: ["bifrost-deployment-guides-ecs", "bifrost-deployment-guides-ecs-11", "bifrost-deployment-guides-ecs-13"]
---

# ECS

> Source: https://docs.getbifrost.ai/deployment-guides/ecs.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use ECS: Deployment Methods (cont. 21).

## Deployment Methods (cont. 21)

    ```yaml theme={null}
    AWSTemplateFormatVersion: '2010-09-09'
    Description: 'Deploy Bifrost service on ECS'

    Parameters:
      ClusterName:
        Type: String
        Default: bifrost-cluster
        Description: Name of the ECS cluster

      ServiceName:
        Type: String
        Default: bifrost-service
        Description: Name of the ECS service

      TaskFamily:
        Type: String
        Default: bifrost-task
        Description: Task definition family name

      ImageTag:
        Type: String
        Default: latest
        Description: Bifrost Docker image tag

      LaunchType:
        Type: String
        Default: FARGATE
        AllowedValues:
          - FARGATE
          - EC2
        Description: ECS launch type

      ContainerPort:
        Type: Number
        Default: 8080
        Description: Container port

      DesiredCount:
        Type: Number
        Default: 1
        Description: Desired number of tasks

      VpcId:
        Type: AWS::EC2::VPC::Id
        Description: VPC ID where the service will run

      SubnetIds:
        Type: List<AWS::EC2::Subnet::Id>
        Description: Subnet IDs for the service (use public subnets for direct access)

      SecurityGroupIds:
        Type: List<AWS::EC2::SecurityGroup::Id>
        Description: Security group IDs (must allow inbound on ContainerPort)

      ConfigSecretArn:
        Type: String
        Default: ''
        Description: (Optional) ARN of Secrets Manager secret or SSM parameter containing config.json

      ExecutionRoleArn:
        Type: String
        Default: ''
        Description: (Optional) ECS task execution role ARN (will create default if not provided)

      TaskRoleArn:
        Type: String
        Default: ''
        Description: (Optional) ECS task role ARN

      TargetGroupArn:
        Type: String
        Default: ''
        Description: (Optional) ALB target group ARN for load balancing

      AssignPublicIp:
        Type: String
        Default: ENABLED
        AllowedValues:
          - ENABLED
          - DISABLED
        Description: Assign public IP to tasks (ENABLED for direct access without load balancer)

    Conditions:
      IsFargate: !Equals [!Ref LaunchType, FARGATE]
      HasSecret: !Not [!Equals [!Ref ConfigSecretArn, '']]
      HasExecutionRole: !Not [!Equals [!Ref ExecutionRoleArn, '']]
      HasTaskRole: !Not [!Equals [!Ref TaskRoleArn, '']]
      HasTargetGroup: !Not [!Equals [!Ref TargetGroupArn, '']]
      CreateExecutionRole: !And
        - !Not [!Condition HasExecutionRole]
        - !Condition IsFargate

    Resources:
      # CloudWatch Log Group
      LogGroup:
        Type: AWS::Logs::LogGroup
        Properties:
          LogGroupName: !Sub '/ecs/${TaskFamily}'
          RetentionInDays: 7

      # ECS Task Execution Role (created only if not provided and using Fargate)
      TaskExecutionRole:
        Type: AWS::IAM::Role
        Condition: CreateExecutionRole
        Properties:
          RoleName: !Sub '${ServiceName}-execution-role'
          AssumeRolePolicyDocument:
            Version: '2012-10-17'
            Statement:
              - Effect: Allow
                Principal:
                  Service: ecs-tasks.amazonaws.com
                Action: sts:AssumeRole
          ManagedPolicyArns:
            - arn:aws:iam::aws:policy/service-role/AmazonECSTaskExecutionRolePolicy
          Policies:
            - PolicyName: SecretAccess
              PolicyDocument:
                Version: '2012-10-17'
                Statement:
                  - Effect: Allow
                    Action:
                      - secretsmanager:GetSecretValue
                      - ssm:GetParameter
                      - ssm:GetParameters
                    Resource:
                      - !Sub 'arn:aws:secretsmanager:${AWS::Region}:${AWS::AccountId}:secret:bifrost/*'
                      - !Sub 'arn:aws:ssm:${AWS::Region}:${AWS::AccountId}:parameter/bifrost/*'
                  - Effect: Allow
                    Action:
                      - kms:Decrypt
                    Resource: '*'

      # ECS Task Definition
      TaskDefinition:
        Type: AWS::ECS::TaskDefinition
        Properties:
          Family: !Ref TaskFamily
          NetworkMode: awsvpc
          RequiresCompatibilities:
            - !Ref LaunchType
          Cpu: !If [IsFargate, '512', '256']
          Memory: !If [IsFargate, '1024', '512']
          ExecutionRoleArn: !If
            - HasExecutionRole
            - !Ref ExecutionRoleArn
            - !If
              - CreateExecutionRole
              - !GetAtt TaskExecutionRole.Arn
              - !Ref AWS::NoValue
          TaskRoleArn: !If [HasTaskRole, !Ref TaskRoleArn, !Ref AWS::NoValue]
          ContainerDefinitions:
            - Name: bifrost
              Image: !Sub 'maximhq/bifrost:${ImageTag}'
              Essential: true
              EntryPoint: !If
                - HasSecret
                - - /bin/sh
                  - -c
                - !Ref AWS::NoValue
              Command: !If
                - HasSecret
                - - 'if [ -n "$BIFROST_CONFIG" ]; then echo "$BIFROST_CONFIG" > /app/data/config.json; else echo "ERROR: BIFROST_CONFIG not set" >&2 && exit 1; fi && exec /app/docker-entrypoint.sh /app/main'
                - !Ref AWS::NoValue
              PortMappings:
                - ContainerPort: !Ref ContainerPort
                  Protocol: tcp
              Environment: []
              Secrets: !If
                - HasSecret
                - - Name: BIFROST_CONFIG
                    ValueFrom: !Ref ConfigSecretArn
                - !Ref AWS::NoValue
              HealthCheck:
                Command:
                  - CMD-SHELL
                  - !Sub 'wget --no-verbose --tries=1 --spider http://localhost:${ContainerPort}/health || exit 1'
                Interval: 30
                Timeout: 5
                Retries: 3
                StartPeriod: 60
              LogConfiguration:
                LogDriver: awslogs
                Options:
                  awslogs-group: !Ref LogGroup
                  awslogs-region: !Ref AWS::Region
                  awslogs-stream-prefix: bifrost

      # ECS Service
      Service:
        Type: AWS::ECS::Service
        Properties:
          ServiceName: !Ref ServiceName
          Cluster: !Ref ClusterName
          TaskDefinition: !Ref TaskDefinition
          DesiredCount: !Ref DesiredCount
          LaunchType: !Ref LaunchType
          NetworkConfiguration:
            AwsvpcConfiguration:
              Subnets: !Ref SubnetIds
              SecurityGroups: !Ref SecurityGroupIds
              AssignPublicIp: !Ref AssignPublicIp
          LoadBalancers: !If
            - HasTargetGroup
            - - ContainerName: bifrost
                ContainerPort: !Ref ContainerPort
                TargetGroupArn: !Ref TargetGroupArn
            - !Ref AWS::NoValue
          HealthCheckGracePeriodSeconds: !If [HasTargetGroup, 60, !Ref AWS::NoValue]

    Outputs:
      ServiceName:
        Description: ECS Service Name
        Value: !Ref Service
        Export:
          Name: !Sub '${AWS::StackName}-ServiceName'

      TaskDefinitionArn:
        Description: Task Definition ARN
        Value: !Ref TaskDefinition
        Export:
          Name: !Sub '${AWS::StackName}-TaskDefinitionArn'

      LogGroupName:
        Description: CloudWatch Log Group
        Value: !Ref LogGroup
        Export:
          Name: !Sub '${AWS::StackName}-LogGroupName'

      ExecutionRoleArn:
        Condition: CreateExecutionRole
        Description: Created Task Execution Role ARN
        Value: !GetAtt TaskExecutionRole.Arn
        Export:
          Name: !Sub '${AWS::StackName}-ExecutionRoleArn'
    ```
