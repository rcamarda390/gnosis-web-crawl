---
title: "Elastic Load Balancing - Version 2 examples using AWS CLI: register-targets (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing-v2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Load Balancing - Version 2 examples using AWS CLI: register-targets (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-v2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-v2-code-examples-30.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-v2-code-examples-32.md
---

# Elastic Load Balancing - Version 2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing-v2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Load Balancing - Version 2 examples using AWS CLI: register-targets (cont. 1).

## register-targets (cont. 1)

```
aws elbv2 register-targets \
    --target-group-arn {{arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-tcp-ip-targets/8518e899d173178f}} \
    --targets {{Id=10.0.1.15}} {{Id=10.0.1.23}}
```
This command produces no output.
For more information, see [Register targets for your Network Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/target-group-register-targets.html) in the *Network Load Balancers Guide*.
Example 4: To register a Lambda function as a target
The following register-targets example registers the specified IP addresses with a target group. The target group must have a target type of lambda. You must grant Elastic Load Balancing permission to invoke the Lambda function.

```
aws elbv2 register-targets \
    --target-group-arn {{arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-tcp-ip-targets/8518e899d173178f}} \
    --targets {{Id=arn:aws:lambda:us-west-2:123456789012:function:my-function}}
```
This command produces no output.
For more information, see [Use Lambda functions as targets of an Application Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/lambda-functions.html) in the *Application Load Balancers Guide*.
+  For API details, see [RegisterTargets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elbv2/register-targets.html) in *AWS CLI Command Reference*.

## remove-listener-certificates

<a name="elastic-load-balancing-v2_RemoveListenerCertificates_cli_topic"></a>

The following code example shows how to use remove-listener-certificates.

AWS CLI
To remove a certificate from a secure listener
The following remove-listener-certificates example removes the specified certificate from the specified secure listener.

```
aws elbv2 remove-listener-certificates \
    --listener-arn {{arn:aws:elasticloadbalancing:us-west-2:123456789012:listener/app/my-load-balancer/50dc6c495c0c9188/f2f7dc8efc522ab2}} \
    --certificates {{CertificateArn=arn:aws:acm:us-west-2:123456789012:certificate/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [SSL certificates for your Application Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/https-listener-certificates.html) in the *Application Load Balancers Guide*.
+  For API details, see [RemoveListenerCertificates](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elbv2/remove-listener-certificates.html) in *AWS CLI Command Reference*.

## remove-tags

<a name="elastic-load-balancing-v2_RemoveTags_cli_topic"></a>

The following code example shows how to use remove-tags.

AWS CLI
To remove tags from a load balancer
The following remove-tags example removes the project and department tags from the specified load balancer.

```
aws elbv2 remove-tags \
    --resource-arns {{arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188}} \
    --tag-keys {{project}} {{department}}
```
This command produces no output.
For more information, see [Tag an Application Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-tags.html) in the *Application Load Balancers Guide*.
+  For API details, see [RemoveTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elbv2/remove-tags.html) in *AWS CLI Command Reference*.
