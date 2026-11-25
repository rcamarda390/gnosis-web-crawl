---
title: "Auto Scaling examples using AWS CLI: create-auto-scaling-group (cont. 5)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Auto Scaling examples using AWS CLI: create-auto-scaling-group (cont. 5)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-6.md
---

# Auto Scaling examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Auto Scaling examples using AWS CLI: create-auto-scaling-group (cont. 5).

## create-auto-scaling-group (cont. 5)

```
{
    "AutoScalingGroupName": "my-asg",
    "LaunchTemplate": {
        "LaunchTemplateId": "lt-1234567890abcde12"
    },
    "LifecycleHookSpecificationList": [{
        "LifecycleHookName": "my-termination-hook",
        "LifecycleTransition": "autoscaling:EC2_INSTANCE_TERMINATING",
        "HeartbeatTimeout": 120,
        "DefaultResult": "CONTINUE"
    }],
    "MinSize": 1,
    "MaxSize": 5,
    "TargetGroupARNs": [
        "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067"
    ],
    "VPCZoneIdentifier": "subnet-5ea0c127,subnet-6194ea3b,subnet-c934b782"
}
```
This command produces no output.
For more information, see [Amazon EC2 Auto Scaling lifecycle hooks](https://docs.aws.amazon.com/autoscaling/ec2/userguide/lifecycle-hooks.html) in the *Amazon EC2 Auto Scaling User Guide*.
Example 8: To specify a custom termination policy
The following create-auto-scaling-group example creates an Auto Scaling group that specifies a custom Lambda function termination policy that tells Amazon EC2 Auto Scaling which instances are safe to terminate on scale in.

```
aws autoscaling create-auto-scaling-group \
    --auto-scaling-group-name {{my-asg-single-instance}} \
    --launch-template {{LaunchTemplateName=my-template-for-auto-scaling}} \
    --min-size {{1}} \
    --max-size {{5}} \
    --termination-policies {{"arn:aws:lambda:us-west-2:123456789012:function:HelloFunction:prod"}} \
    --vpc-zone-identifier {{"subnet-5ea0c127,subnet-6194ea3b,subnet-c934b782"}}
```
This command produces no output.
For more information, see [Creating a custom termination policy with Lambda](https://docs.aws.amazon.com/autoscaling/ec2/userguide/lambda-custom-termination-policy.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [CreateAutoScalingGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/create-auto-scaling-group.html) in *AWS CLI Command Reference*.

## create-launch-configuration

<a name="auto-scaling_CreateLaunchConfiguration_cli_topic"></a>

The following code example shows how to use create-launch-configuration.

AWS CLI
Example 1: To create a launch configuration
The following create-launch-configuration example creates a simple launch configuration.

```
aws autoscaling create-launch-configuration \
    --launch-configuration-name {{my-lc}} \
    --image-id {{ami-04d5cc9b88example}} \
    --instance-type {{m5.large}}
```
This command produces no output.
For more information, see [Creating a launch configuration](https://docs.aws.amazon.com/autoscaling/ec2/userguide/create-launch-config.html) in the *Amazon EC2 Auto Scaling User Guide*.
Example 2: To create a launch configuration with a security group, key pair, and bootstrapping script
The following create-launch-configuration example creates a launch configuration with a security group, a key pair, and a bootstrapping script contained in the user data.

```
aws autoscaling create-launch-configuration \
    --launch-configuration-name {{my-lc}} \
    --image-id {{ami-04d5cc9b88example}} \
    --instance-type {{m5.large}} \
    --security-groups {{sg-eb2af88example}} \
    --key-name {{my-key-pair}} \
    --user-data {{file://myuserdata.txt}}
```
Contents of myuserdata.txt:

```
#!/bin/bash
yum update -y
yum install -y httpd
systemctl start httpd
systemctl enable httpd
```
This command produces no output.
For more information, see [Creating a launch configuration](https://docs.aws.amazon.com/autoscaling/ec2/userguide/create-launch-config.html) in the *Amazon EC2 Auto Scaling User Guide*.
Example 3: To create a launch configuration with an IAM role
The following create-launch-configuration example creates a launch configuration with the instance profile name of an IAM role.
