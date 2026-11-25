---
title: "ElastiCache examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticache_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use ElastiCache examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples-2.md
---

# ElastiCache examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticache_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ElastiCache examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with ElastiCache.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## add-tags-to-resource

<a name="elasticache_AddTagsToResource_cli_topic"></a>

The following code example shows how to use add-tags-to-resource.

AWS CLI
To add tags to a resource
The following add-tags-to-resource example adds up to 10 tags, key-value pairs, to a cluster or snapshot resource.

```
aws elasticache add-tags-to-resource \
    --resource-name {{"arn:aws:elasticache:us-west-2:1234567890:cluster:my-mem-cluster"}} \
    --tags Key="APIVersion",Value="20150202" Key="Service",Value="ElastiCache"
```
Output:

```
{
    "TagList": [
        {
            "Value": "20150202",
            "Key": "APIVersion"
        },
        {
            "Value": "ElastiCache",
            "Key": "Service"
        }
    ]
}
```
For more information, see [Monitoring Costs with Cost Allocation Tags](https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/Tagging.html) in the *Elasticache User Guide*.
+  For API details, see [AddTagsToResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticache/add-tags-to-resource.html) in *AWS CLI Command Reference*.

## authorize-cache-security-group-ingress

<a name="elasticache_AuthorizeCacheSecurityGroupIngress_cli_topic"></a>

The following code example shows how to use authorize-cache-security-group-ingress.

AWS CLI
To authorize cache security group for ingress
The following authorize-cache-security-group-ingress example allows network ingress to a cache security group.

```
aws elasticache authorize-cache-security-group-ingress \
    --cache-security-group-name {{"my-sec-grp"}} \
    --ec2-security-group-name {{"my-ec2-sec-grp"}} \
    --ec2-security-group-owner-id {{"1234567890"}}
```
Output:

```
{
    "CacheSecurityGroup": {
        "OwnerId": "123456789012",
        "CacheSecurityGroupName": "my-sec-grp",
        "Description": "My cache security group",
        "EC2SecurityGroups": [
            {
                "Status": "authorizing",
                "EC2SecurityGroupName": "my-ec2-sec-grp",
                "EC2SecurityGroupOwnerId": "1234567890"
            }
        ],
        "ARN": "arn:aws:elasticache:us-west-2:123456789012:securitygroup:my-sec-grp"
    }
}
```
For more information, see [Self-Service Updates in Amazon ElastiCache](https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/Self-Service-Updates.html) in the *Elasticache User Guide*.
+  For API details, see [AuthorizeCacheSecurityGroupIngress](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticache/authorize-cache-security-group-ingress.html) in *AWS CLI Command Reference*.
