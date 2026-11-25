---
title: "Elastic Load Balancing - Version 1 examples using AWS CLI: configure-health-check"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Load Balancing - Version 1 examples using AWS CLI: configure-health-check."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-3.md
---

# Elastic Load Balancing - Version 1 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Load Balancing - Version 1 examples using AWS CLI: configure-health-check.

## configure-health-check

<a name="elastic-load-balancing_ConfigureHealthCheck_cli_topic"></a>

The following code example shows how to use configure-health-check.

AWS CLI
To specify the health check settings for your backend EC2 instances
The following configure-health-check example specifies the health check settings used to evaluate the health of your backend EC2 instances.

```
aws elb configure-health-check \
    --load-balancer-name {{my-load-balancer}} \
    --health-check {{Target=HTTP:80/png,Interval=30,UnhealthyThreshold=2,HealthyThreshold=2,Timeout=3}}
```
Output:

```
{
    "HealthCheck": {
        "HealthyThreshold": 2,
        "Interval": 30,
        "Target": "HTTP:80/png",
        "Timeout": 3,
        "UnhealthyThreshold": 2
    }
}
```
For more information, see [Health checks for the instances for your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-healthchecks.html) in the *Classic Load Balancers User Guide*.
+  For API details, see [ConfigureHealthCheck](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/configure-health-check.html) in *AWS CLI Command Reference*.

## create-app-cookie-stickiness-policy

<a name="elastic-load-balancing_CreateAppCookieStickinessPolicy_cli_topic"></a>

The following code example shows how to use create-app-cookie-stickiness-policy.

AWS CLI
To generate a stickiness policy for your HTTPS load balancer
The following create-app-cookie-stickiness-policy example generates a stickiness policy that follows the sticky session lifetimes of the application-generated cookie.

```
aws elb create-app-cookie-stickiness-policy \
    --load-balancer-name {{my-load-balancer}} \
    --policy-name {{my-app-cookie-policy}} \
    --cookie-name {{my-app-cookie}}
```
This command produces no output.
For more information, see [Configure sticky sessions for your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-sticky-sessions.html) in the *Classic Load Balancers User Guide*.
+  For API details, see [CreateAppCookieStickinessPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/create-app-cookie-stickiness-policy.html) in *AWS CLI Command Reference*.

## create-lb-cookie-stickiness-policy

<a name="elastic-load-balancing_CreateLbCookieStickinessPolicy_cli_topic"></a>

The following code example shows how to use create-lb-cookie-stickiness-policy.

AWS CLI
To generate a duration-based stickiness policy for your HTTPS load balancer
The following create-lb-cookie-stickiness-policy example generates a stickiness policy with sticky session lifetimes controlled by the specified expiration period.

```
aws elb create-lb-cookie-stickiness-policy \
    --load-balancer-name {{my-load-balancer}} \
    --policy-name {{my-duration-cookie-policy}} \
    --cookie-expiration-period {{60}}
```
This command produces no output.
For more information, see [Configure sticky sessions for your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-sticky-sessions.html) in the *Classic Load Balancers User Guide*.
+  For API details, see [CreateLbCookieStickinessPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/create-lb-cookie-stickiness-policy.html) in *AWS CLI Command Reference*.
