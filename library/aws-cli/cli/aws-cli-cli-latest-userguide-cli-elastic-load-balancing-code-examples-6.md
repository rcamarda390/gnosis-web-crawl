---
title: "Elastic Load Balancing - Version 1 examples using AWS CLI: delete-load-balancer-listeners"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Load Balancing - Version 1 examples using AWS CLI: delete-load-balancer-listeners."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-7.md
---

# Elastic Load Balancing - Version 1 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Load Balancing - Version 1 examples using AWS CLI: delete-load-balancer-listeners.

## delete-load-balancer-listeners

<a name="elastic-load-balancing_DeleteLoadBalancerListeners_cli_topic"></a>

The following code example shows how to use delete-load-balancer-listeners.

AWS CLI
To delete a listener from your load balancer
The following delete-load-balancer-listeners example deletes the listener for the specified port from the specified load balancer.

```
aws elb delete-load-balancer-listeners \
    --load-balancer-name {{my-load-balancer}} \
    --load-balancer-ports {{80}}
```
This command produces no output.
For more information, see [Listeners for your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-listener-config.html) in the *Classic Load Balancers User Guide*.
+  For API details, see [DeleteLoadBalancerListeners](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/delete-load-balancer-listeners.html) in *AWS CLI Command Reference*.

## delete-load-balancer-policy

<a name="elastic-load-balancing_DeleteLoadBalancerPolicy_cli_topic"></a>

The following code example shows how to use delete-load-balancer-policy.

AWS CLI
To delete a policy from your load balancer
The following delete-load-balancer-policy example deletes the specified policy from the specified load balancer. The policy must not be enabled on any listener.

```
aws elb delete-load-balancer-policy \
    --load-balancer-name {{my-load-balancer}} \
    --policy-name {{my-duration-cookie-policy}}
```
This command produces no output.
For more information, see [Configure sticky sessions for your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-sticky-sessions.html) in the *Classic Load Balancers User Guide*.
+  For API details, see [DeleteLoadBalancerPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/delete-load-balancer-policy.html) in *AWS CLI Command Reference*.

## delete-load-balancer

<a name="elastic-load-balancing_DeleteLoadBalancer_cli_topic"></a>

The following code example shows how to use delete-load-balancer.

AWS CLI
To delete a load balancer
The following delete-load-balancer example deletes the specified load balancer.

```
aws elb delete-load-balancer \
    --load-balancer-name {{my-load-balancer}}
```
This command produces no output.
For more information, see [Create an internet-facing Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-getting-started.html) in the *Classic Load Balancers User Guide*.
+  For API details, see [DeleteLoadBalancer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/delete-load-balancer.html) in *AWS CLI Command Reference*.

## deregister-instances-from-load-balancer

<a name="elastic-load-balancing_DeregisterInstancesFromLoadBalancer_cli_topic"></a>

The following code example shows how to use deregister-instances-from-load-balancer.

AWS CLI
To deregister instances from a load balancer
The following deregister-instances-from-load-balancer example deregisters the specified instance from the specified load balancer.

```
aws elb deregister-instances-from-load-balancer \
    --load-balancer-name {{my-load-balancer}} \
    --instances {{i-d6f6fae3}}
```
Output:

```
{
    "Instances": [
        {
            "InstanceId": "i-207d9717"
        },
        {
            "InstanceId": "i-afefb49b"
        }
    ]
}
```
For more information, see [Register instances with your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-deregister-register-instances.html) in the *Classic Load Balancers User Guide*.
+  For API details, see [DeregisterInstancesFromLoadBalancer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/deregister-instances-from-load-balancer.html) in *AWS CLI Command Reference*.
