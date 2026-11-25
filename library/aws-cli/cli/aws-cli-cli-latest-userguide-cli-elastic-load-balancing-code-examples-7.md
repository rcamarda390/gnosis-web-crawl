---
title: "Elastic Load Balancing - Version 1 examples using AWS CLI: describe-account-limits"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Load Balancing - Version 1 examples using AWS CLI: describe-account-limits."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-8.md
---

# Elastic Load Balancing - Version 1 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Load Balancing - Version 1 examples using AWS CLI: describe-account-limits.

## describe-account-limits

<a name="elastic-load-balancing_DescribeAccountLimits_cli_topic"></a>

The following code example shows how to use describe-account-limits.

AWS CLI
To describe your Classic Load Balancer limits
The following describe-account-limits example displays details about the Classic Load Balancer limits for your AWS account.

```
aws elb describe-account-limits
```
Output:

```
{
    "Limits": [
        {
            "Name": "classic-load-balancers",
            "Max": "20"
        },
        {
            "Name": "classic-listeners",
            "Max": "100"
        },
        {
            "Name": "classic-registered-instances",
            "Max": "1000"
        }
    ]
}
```
For more information, see [Quotas for your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-limits.html) in the *Classic Load Balancers User Guide*.
+  For API details, see [DescribeAccountLimits](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/describe-account-limits.html) in *AWS CLI Command Reference*.

## describe-instance-health

<a name="elastic-load-balancing_DescribeInstanceHealth_cli_topic"></a>

The following code example shows how to use describe-instance-health.

AWS CLI
Example 1: To describe the health of the instances for a load balancer
The following describe-instance-health example describes the health of the instances for the specified load balancer.

```
aws elb describe-instance-health \
    --load-balancer-name {{my-load-balancer}}
```
Output:

```
{
    "InstanceStates": [
        {
            "InstanceId": "i-207d9717",
            "ReasonCode": "N/A",
            "State": "InService",
            "Description": "N/A"
        },
        {
            "InstanceId": "i-afefb49b",
            "ReasonCode": "N/A",
            "State": "InService",
            "Description": "N/A"
        }
    ]
}
```
For more information, see [Health checks for the instances for your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-healthchecks.html) in the *Classic Load Balancers User Guide*.
Example 2: To describe the health of an instance for a load balancer
The following describe-instance-health example describes the health of the specified instance for the specified load balancer.

```
aws elb describe-instance-health \
    --load-balancer-name {{my-load-balancer}} \
    --instances {{i-7299c809}}
```
The following is an example response for an instance that is registering.
Output:

```
{
    "InstanceStates": [
        {
            "InstanceId": "i-7299c809",
            "ReasonCode": "ELB",
            "State": "OutOfService",
            "Description": "Instance registration is still in progress."
        }
    ]
}
```
The following is an example response for an unhealthy instance.
Output:

## describe-instance-health (cont. 1)

```
{
    "InstanceStates": [
        {
            "InstanceId": "i-7299c809",
            "ReasonCode": "Instance",
            "State": "OutOfService",
            "Description": "Instance has failed at least the UnhealthyThreshold number of health checks consecutively."
        }
    ]
}
```
For more information, see [Troubleshoot a Classic Load Balancer: Health checks](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/ts-elb-healthcheck.html) in the *Classic Load Balancers User Guide*.
+  For API details, see [DescribeInstanceHealth](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/describe-instance-health.html) in *AWS CLI Command Reference*.
