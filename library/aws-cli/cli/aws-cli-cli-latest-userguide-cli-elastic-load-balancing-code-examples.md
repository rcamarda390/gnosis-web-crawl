---
title: "Elastic Load Balancing - Version 1 examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Load Balancing - Version 1 examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-2.md
---

# Elastic Load Balancing - Version 1 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Load Balancing - Version 1 examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Elastic Load Balancing - Version 1.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## add-tags

<a name="elastic-load-balancing_AddTags_cli_topic"></a>

The following code example shows how to use add-tags.

AWS CLI
To add a tag to a load balancer
The following add-tags example adds tags to the specified load balancer.

```
aws elb add-tags \
    --load-balancer-names {{my-load-balancer}} \
    --tags {{"Key=project,Value=lima"}} {{"Key=department,Value=digital-media"}}
```
This command produces no output.
For more information, see [Tag your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/add-remove-tags.html) in the *Classic Load Balancers Guide*.
+  For API details, see [AddTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/add-tags.html) in *AWS CLI Command Reference*.

## apply-security-groups-to-load-balancer

<a name="elastic-load-balancing_ApplySecurityGroupsToLoadBalancer_cli_topic"></a>

The following code example shows how to use apply-security-groups-to-load-balancer.

AWS CLI
To associate a security group with a load balancer in a VPC
The following apply-security-groups-to-load-balancer example associates a security group with the specified load balancer in a VPC.

```
aws elb apply-security-groups-to-load-balancer \
    --load-balancer-name {{my-load-balancer}} \
    --security-groups {{sg-fc448899}}
```
Output:

```
{
    "SecurityGroups": [
        "sg-fc448899"
    ]
}
```
For more information, see [Configure security groups for your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-vpc-security-groups.html) in the *Classic Load Balancers Guide*.
+  For API details, see [ApplySecurityGroupsToLoadBalancer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/apply-security-groups-to-load-balancer.html) in *AWS CLI Command Reference*.

## attach-load-balancer-to-subnets

<a name="elastic-load-balancing_AttachLoadBalancerToSubnets_cli_topic"></a>

The following code example shows how to use attach-load-balancer-to-subnets.

AWS CLI
To attach subnets to a load balancer
The following attach-load-balancer-to-subnets example adds the specified subnet to the set of configured subnets for the specified load balancer.

```
aws elb attach-load-balancer-to-subnets \
    --load-balancer-name {{my-load-balancer}} \
    --subnets {{subnet-0ecac448}}
```
Output:

```
{
    "Subnets": [
        "subnet-15aaab61",
        "subnet-0ecac448"
    ]
}
```
For more information, see [Configure subnets for your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-manage-subnets.html) in the *Classic Load Balancers User Guide*.
+  For API details, see [AttachLoadBalancerToSubnets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/attach-load-balancer-to-subnets.html) in *AWS CLI Command Reference*.
