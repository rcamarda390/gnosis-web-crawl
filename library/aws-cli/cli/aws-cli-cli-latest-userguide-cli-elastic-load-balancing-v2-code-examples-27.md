---
title: "Elastic Load Balancing - Version 2 examples using AWS CLI: modify-listener (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing-v2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Load Balancing - Version 2 examples using AWS CLI: modify-listener (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-v2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-v2-code-examples-26.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-v2-code-examples-28.md
---

# Elastic Load Balancing - Version 2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing-v2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Load Balancing - Version 2 examples using AWS CLI: modify-listener (cont. 2).

## modify-listener (cont. 2)

```
{
    "Listeners": [
        {
            "ListenerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener/app/my-load-balancer/50dc6c495c0c9188/0467ef3c8400ae65",
            "LoadBalancerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188",
            "Protocol": "HTTPS",
            "Port": 443,
            "DefaultActions": [
                {
                    "Type": "forward",
                    "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067"
                }
            ],
            "SslPolicy": "ELBSecurityPolicy-2015-05",
            "Certificates": [
                {
                    "CertificateArn": "arn:aws:iam::123456789012:server-certificate/my-new-server-cert"
                }
            ]
        }
    ]
}
```
For more information, see [Listener rules](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/listener-rules.html) in the *Application Load Balancers User Guide*.
+  For API details, see [ModifyListener](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elbv2/modify-listener.html) in *AWS CLI Command Reference*.

## modify-load-balancer-attributes

<a name="elastic-load-balancing-v2_ModifyLoadBalancerAttributes_cli_topic"></a>

The following code example shows how to use modify-load-balancer-attributes.

AWS CLI
Example 1: To enable deletion protection
The following modify-load-balancer-attributes example enables deletion protection for the specified load balancer.

```
aws elbv2 modify-load-balancer-attributes \
    --load-balancer-arn {{arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188}} \
    --attributes {{Key=deletion_protection.enabled,Value=true}}
```
Output:

```
{
    "Attributes": [
        {
            "Value": "true",
            "Key": "deletion_protection.enabled"
        },
        {
            "Value": "false",
            "Key": "access_logs.s3.enabled"
        },
        {
            "Value": "60",
            "Key": "idle_timeout.timeout_seconds"
        },
        {
            "Value": "",
            "Key": "access_logs.s3.prefix"
        },
        {
            "Value": "",
            "Key": "access_logs.s3.bucket"
        }
    ]
}
```
For more information, see [Edit attributes for your Application Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/edit-load-balancer-attributes.html#deletion-protection) in the *Application Load Balancers Guide*.
Example 2: To change the idle timeout
The following modify-load-balancer-attributes example changes the idle timeout value for the specified load balancer.

```
aws elbv2 modify-load-balancer-attributes \
    --load-balancer-arn {{arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188}} \
    --attributes {{Key=idle_timeout.timeout_seconds,Value=30}}
```
Output:
