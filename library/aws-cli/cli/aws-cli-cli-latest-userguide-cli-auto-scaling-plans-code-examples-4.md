---
title: "Auto Scaling Plans examples using AWS CLI: get-scaling-plan-resource-forecast-data"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling-plans_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Auto Scaling Plans examples using AWS CLI: get-scaling-plan-resource-forecast-data."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-plans-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-plans-code-examples-3.md
---

# Auto Scaling Plans examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling-plans_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Auto Scaling Plans examples using AWS CLI: get-scaling-plan-resource-forecast-data.

## get-scaling-plan-resource-forecast-data

<a name="auto-scaling-plans_GetScalingPlanResourceForecastData_cli_topic"></a>

The following code example shows how to use get-scaling-plan-resource-forecast-data.

AWS CLI
To retrieve load forecast data
The following get-scaling-plan-resource-forecast-data example retrieves load forecast data for a scalable resource (an Auto Scaling group) that is associated with the specified scaling plan.

```
aws autoscaling-plans get-scaling-plan-resource-forecast-data \
    --scaling-plan-name {{my-scaling-plan}} \
    --scaling-plan-version {{1}} \
    --service-namespace {{"autoscaling"}} \
    --resource-id {{autoScalingGroup/my-asg}} \
    --scalable-dimension {{"autoscaling:autoScalingGroup:DesiredCapacity"}} \
    --forecast-data-type {{"LoadForecast"}} \
    --start-time {{"2019-08-30T00:00:00Z"}} \
    --end-time {{"2019-09-06T00:00:00Z"}}
```
Output:

```
{
    "Datapoints": [
        {
            "Timestamp": "2019-08-30T00:00:00+00:00",
            "Value": 400.0
        },
        {
            "Timestamp": "2019-08-30T01:00:00+00:00",
            "Value": 420.0
        },
        {
            "Timestamp": "2019-08-30T02:00:00+00:00",
            "Value": 435.0
        }
    ]
}
```
For more information, see [What Is AWS Auto Scaling](https://docs.aws.amazon.com/autoscaling/plans/userguide/what-is-aws-auto-scaling.html) in the *AWS Auto Scaling User Guide*.
+  For API details, see [GetScalingPlanResourceForecastData](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling-plans/get-scaling-plan-resource-forecast-data.html) in *AWS CLI Command Reference*.

## update-scaling-plan

<a name="auto-scaling-plans_UpdateScalingPlan_cli_topic"></a>

The following code example shows how to use update-scaling-plan.

AWS CLI
To update a scaling plan
The following update-scaling-plan example modifies the scaling metric for an Auto Scaling group in the specified scaling plan.

```
aws autoscaling-plans update-scaling-plan \
    --scaling-plan-name {{my-scaling-plan}} \
    --scaling-plan-version {{1}} \
    --scaling-instructions '{{{"ScalableDimension":"autoscaling:autoScalingGroup:DesiredCapacity","ResourceId":"autoScalingGroup/my-asg","ServiceNamespace":"autoscaling","TargetTrackingConfigurations":[{"PredefinedScalingMetricSpecification": {"PredefinedScalingMetricType":"ALBRequestCountPerTarget","ResourceLabel":"app/my-alb/f37c06a68c1748aa/targetgroup/my-target-group/6d4ea56ca2d6a18d"},"TargetValue":40.0}],"MinCapacity": 1,"MaxCapacity": 10}}}'
```
This command produces no output.
For more information, see [What Is AWS Auto Scaling?](https://docs.aws.amazon.com/autoscaling/plans/userguide/what-is-aws-auto-scaling.html) in the *AWS Auto Scaling User Guide*.
+  For API details, see [UpdateScalingPlan](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling-plans/update-scaling-plan.html) in *AWS CLI Command Reference*.
