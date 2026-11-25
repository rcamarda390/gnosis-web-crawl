---
title: "Elastic Load Balancing - Version 1 examples using AWS CLI: create-load-balancer-listeners"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Load Balancing - Version 1 examples using AWS CLI: create-load-balancer-listeners."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-4.md
---

# Elastic Load Balancing - Version 1 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Load Balancing - Version 1 examples using AWS CLI: create-load-balancer-listeners.

## create-load-balancer-listeners

<a name="elastic-load-balancing_CreateLoadBalancerListeners_cli_topic"></a>

The following code example shows how to use create-load-balancer-listeners.

AWS CLI
Example 1: To create HTTP listeners for a load balancer
The following create-load-balancer-listeners example creates a listener for your load balancer at port 80 using the HTTP protocol.

```
aws elb create-load-balancer-listeners \
    --load-balancer-name {{my-load-balancer}} \
    --listeners {{"Protocol=HTTP,LoadBalancerPort=80,InstanceProtocol=HTTP,InstancePort=80"}}
```
This command produces no output.
For more information, see [Listeners for your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-listener-config.html) in the *Classic Load Balancers User Guide*.
Example 2: To create HTTPS listeners for a load balancer
The following create-load-balancer-listeners example creates a listener for your load balancer at port 443 using the HTTPS protocol.

```
aws elb create-load-balancer-listeners \
    --load-balancer-name {{my-load-balancer}} \
    --listeners {{"Protocol=HTTPS,LoadBalancerPort=443,InstanceProtocol=HTTP,InstancePort=80"}}
```
This command produces no output.
For more information, see [Configure an HTTPS listener for your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-add-or-delete-listeners.html) in the *Classic Load Balancers User Guide*.
+  For API details, see [CreateLoadBalancerListeners](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/create-load-balancer-listeners.html) in *AWS CLI Command Reference*.

## create-load-balancer-policy

<a name="elastic-load-balancing_CreateLoadBalancerPolicy_cli_topic"></a>

The following code example shows how to use create-load-balancer-policy.

AWS CLI
Example 1: To create a policy that enables Proxy Protocol on a load balancer
The following create-load-balancer-policy example creates a policy that enables Proxy Protocol on the specified load balancer.

```
aws elb create-load-balancer-policy \
    --load-balancer-name {{my-load-balancer}} \
    --policy-name {{my-ProxyProtocol-policy}} \
    --policy-type-name {{ProxyProtocolPolicyType}} \
    --policy-attributes {{AttributeName=ProxyProtocol,AttributeValue=true}}
```
This command produces no output.
For more information, see [Configure proxy protocol for your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/enable-proxy-protocol.html) in the *Classic Load Balancers User Guide*.
Example 2: To create an SSL negotiation policy using the recommended security policy
The following create-load-balancer-policy example creates an SSL negotiation policy for the specified HTTPS load balancer using the recommended security policy.

```
aws elb create-load-balancer-policy \
    --load-balancer-name {{my-load-balancer}} \
    --policy-name {{my-SSLNegotiation-policy}} \
    --policy-type-name {{SSLNegotiationPolicyType}} \
    --policy-attributes {{AttributeName=Reference-Security-Policy,AttributeValue=ELBSecurityPolicy-2015-03}}
```
This command produces no output.
For more information, see [SSL negotiation configurations for Classic Load Balancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-ssl-security-policy.html) in the *Classic Load Balancers User Guide*.
Example 3: To create an SSL negotiation policy using a custom security policy
The following create-load-balancer-policy example creates an SSL negotiation policy for your HTTPS load balancer using a custom security policy by enabling the protocols and the ciphers.
