---
title: "Auto Scaling Plans examples using AWS CLI: describe-scaling-plan-resources"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling-plans_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Auto Scaling Plans examples using AWS CLI: describe-scaling-plan-resources."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-plans-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-plans-code-examples-3.md
---

# Auto Scaling Plans examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling-plans_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Auto Scaling Plans examples using AWS CLI: describe-scaling-plan-resources.

## describe-scaling-plan-resources

<a name="auto-scaling-plans_DescribeScalingPlanResources_cli_topic"></a>

The following code example shows how to use describe-scaling-plan-resources.

AWS CLI
To describe the scalable resources for a scaling plan
The following describe-scaling-plan-resources example displays details about the single scalable resource (an Auto Scaling group) that is associated with the specified scaling plan.

```
aws autoscaling-plans describe-scaling-plan-resources \
    --scaling-plan-name {{my-scaling-plan}} \
    --scaling-plan-version {{1}}
```
Output:

## describe-scaling-plan-resources (cont. 1)

```
{
    "ScalingPlanResources": [
        {
            "ScalableDimension": "autoscaling:autoScalingGroup:DesiredCapacity",
            "ScalingPlanVersion": 1,
            "ResourceId": "autoScalingGroup/my-asg",
            "ScalingStatusCode": "Active",
            "ScalingStatusMessage": "Target tracking scaling policies have been applied to the resource.",
            "ScalingPolicies": [
                {
                    "PolicyName": "AutoScaling-my-asg-b1ab65ae-4be3-4634-bd64-c7471662b251",
                    "PolicyType": "TargetTrackingScaling",
                    "TargetTrackingConfiguration": {
                        "PredefinedScalingMetricSpecification": {
                            "PredefinedScalingMetricType": "ALBRequestCountPerTarget",
                            "ResourceLabel": "app/my-alb/f37c06a68c1748aa/targetgroup/my-target-group/6d4ea56ca2d6a18d"
                        },
                        "TargetValue": 40.0
                    }
                }
            ],
            "ServiceNamespace": "autoscaling",
            "ScalingPlanName": "my-scaling-plan"
        }
    ]
}
```
For more information, see [What Is AWS Auto Scaling?](https://docs.aws.amazon.com/autoscaling/plans/userguide/what-is-aws-auto-scaling.html) in the *AWS Auto Scaling User Guide*.
+  For API details, see [DescribeScalingPlanResources](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling-plans/describe-scaling-plan-resources.html) in *AWS CLI Command Reference*.

## describe-scaling-plans

<a name="auto-scaling-plans_DescribeScalingPlans_cli_topic"></a>

The following code example shows how to use describe-scaling-plans.

AWS CLI
To describe a scaling plan
The following describe-scaling-plans example displays the details of the specified scaling plan.

```
aws autoscaling-plans describe-scaling-plans \
    --scaling-plan-names {{scaling-plan-with-asg-and-ddb}}
```
Output:
