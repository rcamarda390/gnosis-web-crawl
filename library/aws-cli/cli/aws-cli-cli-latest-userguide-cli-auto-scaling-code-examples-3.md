---
title: "Auto Scaling examples using AWS CLI: create-auto-scaling-group (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Auto Scaling examples using AWS CLI: create-auto-scaling-group (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-4.md
---

# Auto Scaling examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Auto Scaling examples using AWS CLI: create-auto-scaling-group (cont. 1).

## create-auto-scaling-group (cont. 1)

```
aws autoscaling create-auto-scaling-group \
    --auto-scaling-group-name {{my-asg}} \
    --launch-template {{LaunchTemplateId=lt-1234567890abcde12}} \
    --target-group-arns {{arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/943f017f100becff}} \
    --health-check-type {{ELB}} \
    --health-check-grace-period {{600}} \
    --min-size {{1}} \
    --max-size {{5}} \
    --vpc-zone-identifier {{"subnet-5ea0c127,subnet-6194ea3b,subnet-c934b782"}}
```
This command produces no output.
For more information, see [Elastic Load Balancing and Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/autoscaling-load-balancer.html) in the *Amazon EC2 Auto Scaling User Guide*.
Example 3: To specify a placement group and use the latest version of the launch template
The following create-auto-scaling-group example launches instances into a placement group within a single Availability Zone. This can be useful for low-latency groups with HPC workloads. This example also specifies the minimum size, maximum size, and desired capacity of the group.

## create-auto-scaling-group (cont. 2)

```
aws autoscaling create-auto-scaling-group \
    --auto-scaling-group-name {{my-asg}} \
    --launch-template LaunchTemplateId=lt-{{1}}234{{5}}67890abcde12,Version='$Latest' \
    --min-size 1 \
    --max-size 5 \
    --desired-capacity {{3}} \
    --placement-group {{my-placement-group}} \
    --vpc-zone-identifier {{"subnet-6194ea3b"}}
```
This command produces no output.
For more information, see [Placement groups](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-groups.html) in the *Amazon EC2 User Guide for Linux Instances*.
Example 4: To specify a single instance Auto Scaling group and use a specific version of the launch template
The following create-auto-scaling-group example creates an Auto Scaling group with minimum and maximum capacity set to 1 to enforce that one instance will be running. The command also specifies v1 of a launch template in which the ID of an existing ENI is specified. When you use a launch template that specifies an existing ENI for eth0, you must specify an Availability Zone for the Auto Scaling group that matches the network interface, without also specifying a subnet ID in the request.

```
aws autoscaling create-auto-scaling-group \
    --auto-scaling-group-name {{my-asg-single-instance}} \
    --launch-template LaunchTemplateName=my-template-for-auto-scaling,Version='{{1}}' \
    --min-size {{1}} \
    --max-size 1 \
    --availability-zones {{us-west-2a}}
```
This command produces no output.
For more information, see [Auto Scaling groups](https://docs.aws.amazon.com/autoscaling/ec2/userguide/AutoScalingGroup.html) in the *Amazon EC2 Auto Scaling User Guide*.
Example 5: To specify a different termination policy
The following create-auto-scaling-group example creates an Auto Scaling group using a launch configuration and sets the termination policy to terminate the oldest instances first. The command also applies a tag to the group and its instances, with a key of Role and a value of WebServer.
