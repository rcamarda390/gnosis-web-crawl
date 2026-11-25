---
title: "Elastic Load Balancing - Version 1 examples using AWS CLI: set-load-balancer-policies-of-listener"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Load Balancing - Version 1 examples using AWS CLI: set-load-balancer-policies-of-listener."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-15.md
---

# Elastic Load Balancing - Version 1 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Load Balancing - Version 1 examples using AWS CLI: set-load-balancer-policies-of-listener.

## set-load-balancer-policies-of-listener

<a name="elastic-load-balancing_SetLoadBalancerPoliciesOfListener_cli_topic"></a>

The following code example shows how to use set-load-balancer-policies-of-listener.

AWS CLI
Example 1: To replace the policies associated with a listener
The following set-load-balancer-policies-of-listener example replaces the policies that are currently associated with the specified listener.

```
aws elb set-load-balancer-policies-of-listener \
    --load-balancer-name {{my-load-balancer}} \
    --load-balancer-port {{443}} \
    --policy-names {{my-SSLNegotiation-policy}}
```
This command produces no output.
For more information, see [Update the SSL negotiation configuration of your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/ssl-config-update.html) in the *Classic Load Balancers Guide*.
Example 2: To remove all policies associated with your listener
The following set-load-balancer-policies-of-listener example removes all policies that are currently associated with the specified listener.

```
aws elb set-load-balancer-policies-of-listener \
    --load-balancer-name {{my-load-balancer}} \
    --load-balancer-port {{443}} \
    --policy-names {{[]}}
```
This command produces no output.
To confirm that the policies are removed from the load balancer, use the describe-load-balancer-policies command.
For more information, see [Update the SSL negotiation configuration of your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/ssl-config-update.html) in the *Classic Load Balancers Guide*.
+  For API details, see [SetLoadBalancerPoliciesOfListener](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/set-load-balancer-policies-of-listener.html) in *AWS CLI Command Reference*.
