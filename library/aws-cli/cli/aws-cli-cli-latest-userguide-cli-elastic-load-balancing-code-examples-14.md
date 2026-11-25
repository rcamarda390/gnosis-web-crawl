---
title: "Elastic Load Balancing - Version 1 examples using AWS CLI: enable-availability-zones-for-load-balancer"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Load Balancing - Version 1 examples using AWS CLI: enable-availability-zones-for-load-balancer."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-15.md
---

# Elastic Load Balancing - Version 1 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Load Balancing - Version 1 examples using AWS CLI: enable-availability-zones-for-load-balancer.

## enable-availability-zones-for-load-balancer

<a name="elastic-load-balancing_EnableAvailabilityZonesForLoadBalancer_cli_topic"></a>

The following code example shows how to use enable-availability-zones-for-load-balancer.

AWS CLI
To enable Availability Zones for a load balancer
The following enable-availability-zones-for-load-balancer example adds the specified Availability Zone to the specified load balancer.

```
aws elb enable-availability-zones-for-load-balancer \
    --load-balancer-name {{my-load-balancer}} \
    --availability-zones {{us-west-2b}}
```
Output:

```
{
    "AvailabilityZones": [
        "us-west-2a",
        "us-west-2b"
    ]
}
```
For more information, see [Configure subnets for your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-manage-subnets.html) in the *Classic Load Balancers Guide*.
+  For API details, see [EnableAvailabilityZonesForLoadBalancer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/enable-availability-zones-for-load-balancer.html) in *AWS CLI Command Reference*.

## modify-load-balancer-attributes

<a name="elastic-load-balancing_ModifyLoadBalancerAttributes_cli_topic"></a>

The following code example shows how to use modify-load-balancer-attributes.

AWS CLI
To modify the attributes of a load balancer
The following modify-load-balancer-attributes example modifies the CrossZoneLoadBalancing attribute of the specified load balancer.

```
aws elb modify-load-balancer-attributes \
    --load-balancer-name {{my-load-balancer}} \
    --load-balancer-attributes "{\"CrossZoneLoadBalancing\":{\"Enabled\":true}}"
```
Output:

```
{
    "LoadBalancerAttributes": {
        "CrossZoneLoadBalancing": {
            "Enabled": true
        }
    },
    "LoadBalancerName": "my-load-balancer"
}
```
For more information, see [Configure cross-zone load balancing for your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/enable-disable-crosszone-lb.html) in the *Classic Load Balancers Guide*.
The following modify-load-balancer-attributes example modifies the ConnectionDraining attribute of the specified load balancer.

```
aws elb modify-load-balancer-attributes \
    --load-balancer-name {{my-load-balancer}} \
    --load-balancer-attributes "{\"ConnectionDraining\":{\"Enabled\":true,\"Timeout\":300}}"
```
Output:

```
{
    "LoadBalancerAttributes": {
        "ConnectionDraining": {
            "Enabled": true,
            "Timeout": 300
        }
    },
    "LoadBalancerName": "my-load-balancer"
}
```
For more information, see [Configure connection draining for your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/config-conn-drain.html) in the *Classic Load Balancers Guide*.
+  For API details, see [ModifyLoadBalancerAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/modify-load-balancer-attributes.html) in *AWS CLI Command Reference*.

## register-instances-with-load-balancer

<a name="elastic-load-balancing_RegisterInstancesWithLoadBalancer_cli_topic"></a>

The following code example shows how to use register-instances-with-load-balancer.

AWS CLI
To register instances with a load balancer
The following register-instances-with-load-balancer example registers the specified instance with the specified load balancer.

```
aws elb register-instances-with-load-balancer \
    --load-balancer-name {{my-load-balancer}} \
    --instances {{i-d6f6fae3}}
```
Output:

```
{
    "Instances": [
        {
            "InstanceId": "i-d6f6fae3"
        },
        {
            "InstanceId": "i-207d9717"
        },
        {
            "InstanceId": "i-afefb49b"
        }
    ]
}
```
For more information, see [Register instances with your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-deregister-register-instances.html) in the *Classic Load Balancers Guide*.
+  For API details, see [RegisterInstancesWithLoadBalancer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/register-instances-with-load-balancer.html) in *AWS CLI Command Reference*.
