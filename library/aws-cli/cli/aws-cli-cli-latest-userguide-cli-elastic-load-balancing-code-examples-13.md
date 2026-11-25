---
title: "Elastic Load Balancing - Version 1 examples using AWS CLI: describe-tags"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Load Balancing - Version 1 examples using AWS CLI: describe-tags."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-14.md
---

# Elastic Load Balancing - Version 1 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Load Balancing - Version 1 examples using AWS CLI: describe-tags.

## describe-tags

<a name="elastic-load-balancing_DescribeTags_cli_topic"></a>

The following code example shows how to use describe-tags.

AWS CLI
To describe the tags assigned to a load balancer
The following describe-tags example describes the tags assigned to the specified load balancer.

```
aws elb describe-tags \
    --load-balancer-names {{my-load-balancer}}
```
Output:

```
{
    "TagDescriptions": [
        {
            "Tags": [
                {
                    "Value": "lima",
                    "Key": "project"
                },
                {
                    "Value": "digital-media",
                    "Key": "department"
                }
            ],
            "LoadBalancerName": "my-load-balancer"
        }
    ]
}
```
For more information, see [Tag your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/add-remove-tags.html) in the *Classic Load Balancers User Guide*.
+  For API details, see [DescribeTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/describe-tags.html) in *AWS CLI Command Reference*.

## detach-load-balancer-from-subnets

<a name="elastic-load-balancing_DetachLoadBalancerFromSubnets_cli_topic"></a>

The following code example shows how to use detach-load-balancer-from-subnets.

AWS CLI
To detach load balancers from subnets
The following detach-load-balancer-from-subnets example detaches the specified load balancer from the specified subnet.

```
aws elb detach-load-balancer-from-subnets \
    --load-balancer-name {{my-load-balancer}} \
    --subnets {{subnet-0ecac448}}
```
Output:

```
{
    "Subnets": [
        "subnet-15aaab61"
    ]
}
```
For more information, see [Configure subnets for your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-manage-subnets.html) in the *Classic Load Balancers User Guide*.
+  For API details, see [DetachLoadBalancerFromSubnets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/detach-load-balancer-from-subnets.html) in *AWS CLI Command Reference*.

## disable-availability-zones-for-load-balancer

<a name="elastic-load-balancing_DisableAvailabilityZonesForLoadBalancer_cli_topic"></a>

The following code example shows how to use disable-availability-zones-for-load-balancer.

AWS CLI
To disable Availability Zones for a load balancer
The following disable-availability-zones-for-load-balancer example removes the specified Availability Zone from the set of Availability Zones for the specified load balancer.

```
aws elb disable-availability-zones-for-load-balancer \
    --load-balancer-name {{my-load-balancer}} \
    --availability-zones {{us-west-2a}}
```
Output:

```
{
    "AvailabilityZones": [
        "us-west-2b"
    ]
}
```
For more information, see [Configure subnets for your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-manage-subnets.html) in the *Classic Load Balancers User Guide*.
+  For API details, see [DisableAvailabilityZonesForLoadBalancer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/disable-availability-zones-for-load-balancer.html) in *AWS CLI Command Reference*.
