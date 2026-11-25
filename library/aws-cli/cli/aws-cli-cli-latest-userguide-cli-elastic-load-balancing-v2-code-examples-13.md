---
title: "Elastic Load Balancing - Version 2 examples using AWS CLI: delete-listener"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing-v2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Load Balancing - Version 2 examples using AWS CLI: delete-listener."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-v2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-v2-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-v2-code-examples-14.md
---

# Elastic Load Balancing - Version 2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing-v2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Load Balancing - Version 2 examples using AWS CLI: delete-listener.

## delete-listener

<a name="elastic-load-balancing-v2_DeleteListener_cli_topic"></a>

The following code example shows how to use delete-listener.

AWS CLI
To delete a listener
The following delete-listener example deletes the specified listener.

```
aws elbv2 delete-listener \
    --listener-arn {{arn:aws:elasticloadbalancing:us-west-2:123456789012:listener/app/my-load-balancer/50dc6c495c0c9188/f2f7dc8efc522ab2}}
```
This command produces no output.
For more information, see [Delete a listener for your Application Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/delete-listener.html) in the *Application Load Balancers Guide*.
+  For API details, see [DeleteListener](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elbv2/delete-listener.html) in *AWS CLI Command Reference*.

## delete-load-balancer

<a name="elastic-load-balancing-v2_DeleteLoadBalancer_cli_topic"></a>

The following code example shows how to use delete-load-balancer.

AWS CLI
To delete a load balancer
The following delete-load-balancer example deletes the specified load balancer.

```
aws elbv2 delete-load-balancer \
    --load-balancer-arn {{arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188}}
```
This command produces no output.
For more information, see [Delete an Application Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-delete.html) in the *Application Load Balancers Guide*.
+  For API details, see [DeleteLoadBalancer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elbv2/delete-load-balancer.html) in *AWS CLI Command Reference*.

## delete-rule

<a name="elastic-load-balancing-v2_DeleteRule_cli_topic"></a>

The following code example shows how to use delete-rule.

AWS CLI
To delete a rule
The following delete-rule example deletes the specified rule.

```
aws elbv2 delete-rule \
    --rule-arn {{arn:aws:elasticloadbalancing:us-west-2:123456789012:listener-rule/app/my-load-balancer/50dc6c495c0c9188/f2f7dc8efc522ab2/1291d13826f405c3}}
```
This command produces no output.
For more information, see [Delete a listener rule for your Application Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/delete-rule.html) in the *Application Load Balancers Guide*.
+  For API details, see [DeleteRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elbv2/delete-rule.html) in *AWS CLI Command Reference*.

## delete-target-group

<a name="elastic-load-balancing-v2_DeleteTargetGroup_cli_topic"></a>

The following code example shows how to use delete-target-group.

AWS CLI
To delete a target group
The following delete-target-group example deletes the specified target group.

```
aws elbv2 delete-target-group \
    --target-group-arn {{arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067}}
```
This command produces no output.
For more information, see [Delete a load balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-delete.html) in the *Application Load Balancer Guide*.
+  For API details, see [DeleteTargetGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elbv2/delete-target-group.html) in *AWS CLI Command Reference*.
