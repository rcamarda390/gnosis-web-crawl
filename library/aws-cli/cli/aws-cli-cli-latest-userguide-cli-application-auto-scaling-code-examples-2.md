---
title: "Application Auto Scaling examples using AWS CLI: deregister-scalable-target"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_application-auto-scaling_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Application Auto Scaling examples using AWS CLI: deregister-scalable-target."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-application-auto-scaling-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-application-auto-scaling-code-examples-3.md
---

# Application Auto Scaling examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_application-auto-scaling_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Application Auto Scaling examples using AWS CLI: deregister-scalable-target.

## deregister-scalable-target

<a name="application-auto-scaling_DeregisterScalableTarget_cli_topic"></a>

The following code example shows how to use deregister-scalable-target.

AWS CLI
To deregister a scalable target
The following deregister-scalable-target example deregisters a scalable target for an Amazon ECS service called web-app that is running in the default cluster.

```
aws application-autoscaling deregister-scalable-target \
    --service-namespace {{ecs}} \
    --scalable-dimension {{ecs:service:DesiredCount}} \
    --resource-id {{service/default/web-app}}
```
This command produces no output.
For more information, see [Application Auto Scaling concepts](https://docs.aws.amazon.com/autoscaling/application/userguide/getting-started.html) in the *Application Auto Scaling User Guide*.
The following deregister-scalable-target example deregisters a scalable target for a custom resource. The custom-resource-id.txt file contains a string that identifies the Resource ID, which, for a custom resource, is the path to the custom resource through your Amazon API Gateway endpoint.

```
aws application-autoscaling deregister-scalable-target \
    --service-namespace {{custom-resource}} \
    --scalable-dimension {{custom-resource:ResourceType:Property}} \
    --resource-id {{file://~/custom-resource-id.txt}}
```
Contents of custom-resource-id.txt:

```
https://example.execute-api.us-west-2.amazonaws.com/prod/scalableTargetDimensions/1-23456789
```
For more information, see [Custom resources and Application Auto Scaling](https://docs.aws.amazon.com/autoscaling/application/userguide/services-that-can-integrate-custom.html) in the *Application Auto Scaling User Guide*.
+  For API details, see [DeregisterScalableTarget](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/application-autoscaling/deregister-scalable-target.html) in *AWS CLI Command Reference*.

## describe-scalable-targets

<a name="application-auto-scaling_DescribeScalableTargets_cli_topic"></a>

The following code example shows how to use describe-scalable-targets.

AWS CLI
To describe scalable targets
The following describe-scalable-targets example describes the scalable targets for the ecs service namespace.

```
aws application-autoscaling describe-scalable-targets \
    --service-namespace {{ecs}}
```
Output:

```
{
    "ScalableTargets": [
        {
            "ServiceNamespace": "ecs",
            "ScalableDimension": "ecs:service:DesiredCount",
            "ResourceId": "service/default/web-app",
            "MinCapacity": 1,
            "MaxCapacity": 10,
            "RoleARN": "arn:aws:iam::123456789012:role/aws-service-role/ecs.application-autoscaling.amazonaws.com/AWSServiceRoleForApplicationAutoScaling_ECSService",
            "CreationTime": 1462558906.199,
            "SuspendedState": {
                "DynamicScalingOutSuspended": false,
                "ScheduledScalingSuspended": false,
                "DynamicScalingInSuspended": false
            },
            "ScalableTargetARN": "arn:aws:application-autoscaling:us-west-2:123456789012:scalable-target/1234abcd56ab78cd901ef1234567890ab123"
        }
    ]
}
```
For more information, see [AWS services that you can use with Application Auto Scaling](https://docs.aws.amazon.com/autoscaling/application/userguide/integrated-services-list.html) in the *Application Auto Scaling User Guide*.
+  For API details, see [DescribeScalableTargets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/application-autoscaling/describe-scalable-targets.html) in *AWS CLI Command Reference*.
