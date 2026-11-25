---
title: "ECS: Deployment Methods (cont. 16)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/ecs.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use ECS: Deployment Methods (cont. 16)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs-8.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs-10.md
---

# ECS

> Source: https://docs.getbifrost.ai/deployment-guides/ecs.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ECS: Deployment Methods (cont. 16).

## Deployment Methods (cont. 16)

>               Service: ecs-tasks.amazonaws.com
>             Action: sts:AssumeRole
>       ManagedPolicyArns:
>         - arn:aws:iam::aws:policy/service-role/AmazonECSTaskExecutionRolePolicy
>       Policies:
>         - PolicyName: SecretAccess
>           PolicyDocument:
>             Version: '2012-10-17'
>             Statement:
>               - Effect: Allow
>                 Action:
>                   - secretsmanager:GetSecretValue
>                   - ssm:GetParameter
>                   - ssm:GetParameters
>                 Resource:
>                   - !Sub 'arn:aws:secretsmanager:${AWS::Region}:${AWS::AccountId}:secret:bifrost/*'
>                   - !Sub 'arn:aws:ssm:${AWS::Region}:${AWS::AccountId}:parameter/bifrost/*'
>               - Effect: Allow
>                 Action:
>                   - kms:Decrypt
>                 Resource: '*'
>
>   # ECS Task Definition
>   TaskDefinition:
>     Type: AWS::ECS::TaskDefinition
>     Properties:
>       Family: !Ref TaskFamily
>       NetworkMode: awsvpc
>       RequiresCompatibilities:
>         - !Ref LaunchType
>       Cpu: !If [IsFargate, '512', '256']
>       Memory: !If [IsFargate, '1024', '512']
>       ExecutionRoleArn: !If
>         - HasExecutionRole
>         - !Ref ExecutionRoleArn
>         - !If
>           - CreateExecutionRole
>           - !GetAtt TaskExecutionRole.Arn
>           - !Ref AWS::NoValue
>       TaskRoleArn: !If [HasTaskRole, !Ref TaskRoleArn, !Ref AWS::NoValue]
>       ContainerDefinitions:
>         - Name: bifrost
>           Image: !Sub 'maximhq/bifrost:${ImageTag}'
>           Essential: true
>           EntryPoint: !If
>             - HasSecret
>             - - /bin/sh
>               - -c
>             - !Ref AWS::NoValue
>           Command: !If
>             - HasSecret

## Deployment Methods (cont. 17)

>             - - 'if [ -n "$BIFROST_CONFIG" ]; then echo "$BIFROST_CONFIG" > /app/data/config.json; else echo "ERROR: BIFROST_CONFIG not set" >&2 && exit 1; fi && exec /app/docker-entrypoint.sh /app/main'
>             - !Ref AWS::NoValue
>           PortMappings:
>             - ContainerPort: !Ref ContainerPort
>               Protocol: tcp
>           Environment: []
>           Secrets: !If
>             - HasSecret
>             - - Name: BIFROST_CONFIG
>                 ValueFrom: !Ref ConfigSecretArn
>             - !Ref AWS::NoValue
>           HealthCheck:
>             Command:
>               - CMD-SHELL
>               - !Sub 'wget --no-verbose --tries=1 --spider http://localhost:${ContainerPort}/health || exit 1'
>             Interval: 30
>             Timeout: 5
>             Retries: 3
>             StartPeriod: 60
>           LogConfiguration:
>             LogDriver: awslogs
>             Options:
>               awslogs-group: !Ref LogGroup
>               awslogs-region: !Ref AWS::Region
>               awslogs-stream-prefix: bifrost
>
>   # ECS Service
>   Service:
>     Type: AWS::ECS::Service
>     Properties:
>       ServiceName: !Ref ServiceName
>       Cluster: !Ref ClusterName
>       TaskDefinition: !Ref TaskDefinition
>       DesiredCount: !Ref DesiredCount
>       LaunchType: !Ref LaunchType
>       NetworkConfiguration:
>         AwsvpcConfiguration:
>           Subnets: !Ref SubnetIds
>           SecurityGroups: !Ref SecurityGroupIds
>           AssignPublicIp: !Ref AssignPublicIp
>       LoadBalancers: !If
>         - HasTargetGroup
>         - - ContainerName: bifrost
>             ContainerPort: !Ref ContainerPort
>             TargetGroupArn: !Ref TargetGroupArn
>         - !Ref AWS::NoValue
>       HealthCheckGracePeriodSeconds: !If [HasTargetGroup, 60, !Ref AWS::NoValue]
>
> Outputs:
>   ServiceName:
>     Description: ECS Service Name
>     Value: !Ref Service
>     Export:
>       Name: !Sub '${AWS::StackName}-ServiceName'
>
