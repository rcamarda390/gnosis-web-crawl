---
title: "Elastic Load Balancing - Version 2 examples using AWS CLI: describe-target-groups"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing-v2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Load Balancing - Version 2 examples using AWS CLI: describe-target-groups."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-v2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-v2-code-examples-23.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-v2-code-examples-25.md
---

# Elastic Load Balancing - Version 2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing-v2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Load Balancing - Version 2 examples using AWS CLI: describe-target-groups.

## describe-target-groups

<a name="elastic-load-balancing-v2_DescribeTargetGroups_cli_topic"></a>

The following code example shows how to use describe-target-groups.

AWS CLI
Example 1: To describe a target group
The following describe-target-groups example displays details for the specified target group.

```
aws elbv2 describe-target-groups \
    --target-group-arns {{arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067}}
```
Output:

```
{
    "TargetGroups": [
        {
            "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067",
            "TargetGroupName": "my-targets",
            "Protocol": "HTTP",
            "Port": 80,
            "VpcId": "vpc-3ac0fb5f",
            "HealthCheckProtocol": "HTTP",
            "HealthCheckPort": "traffic-port",
            "HealthCheckEnabled": true,
            "HealthCheckIntervalSeconds": 30,
            "HealthCheckTimeoutSeconds": 5,
            "HealthyThresholdCount": 5,
            "UnhealthyThresholdCount": 2,
            "HealthCheckPath": "/",
            "Matcher": {
                "HttpCode": "200"
            },
            "LoadBalancerArns": [
                "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188"
            ],
            "TargetType": "instance",
            "ProtocolVersion": "HTTP1",
            "IpAddressType": "ipv4"
        }
    ]
}
```
Example 2: To describe all target groups for a load balancer
The following describe-target-groups example displays details for all target groups for the specified load balancer. The example uses the --query parameter to display only the target group names.

```
aws elbv2 describe-target-groups \
    --load-balancer-arn {{arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188}} \
    --query {{TargetGroups[*].TargetGroupName}}
```
Output:

## describe-target-groups (cont. 1)

```
[
    "my-instance-targets",
    "my-ip-targets",
    "my-lambda-target"
]
```
For more information, see [Target groups](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-target-groups.html) in the *Application Load Balancers Guide*.
+  For API details, see [DescribeTargetGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elbv2/describe-target-groups.html) in *AWS CLI Command Reference*.

## describe-target-health

<a name="elastic-load-balancing-v2_DescribeTargetHealth_cli_topic"></a>

The following code example shows how to use describe-target-health.

AWS CLI
Example 1: To describe the health of the targets for a target group
The following describe-target-health example displays health details for the targets of the specified target group. These targets are healthy.

```
aws elbv2 describe-target-health \
    --target-group-arn {{arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067}}
```
Output:

```
{
    "TargetHealthDescriptions": [
        {
            "HealthCheckPort": "80",
            "Target": {
                "Id": "i-ceddcd4d",
                "Port": 80
            },
            "TargetHealth": {
                "State": "healthy"
            }
        },
        {
            "HealthCheckPort": "80",
            "Target": {
                "Id": "i-0f76fade",
                "Port": 80
            },
            "TargetHealth": {
                "State": "healthy"
            }
        }
    ]
}
```
For more information, see [Check the health of your Application Load Balancer targets](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/check-target-health.html) in the *Application Load Balancers Guide*.
Example 2: To describe the health of a target
The following describe-target-health example displays health details for the specified target. This target is healthy.

```
aws elbv2 describe-target-health \
    --targets {{Id=i-0f76fade,Port=80}} \
    --target-group-arn {{arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067}}
```
Output:
