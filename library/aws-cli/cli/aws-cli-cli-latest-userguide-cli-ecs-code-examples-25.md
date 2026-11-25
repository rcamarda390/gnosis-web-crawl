---
title: "Amazon ECS examples using AWS CLI: list-account-settings"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECS examples using AWS CLI: list-account-settings."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-24.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-26.md
---

# Amazon ECS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECS examples using AWS CLI: list-account-settings.

## list-account-settings

<a name="ecs_ListAccountSettings_cli_topic"></a>

The following code example shows how to use list-account-settings.

AWS CLI
Example 1: To view the account settings for an account
The following list-account-settings example displays the effective account settings for an account.

```
aws ecs list-account-settings \
    --effective-settings
```
Output:

```
{
    "settings": [
        {
            "name": "containerInstanceLongArnFormat",
            "value": "enabled",
            "principalArn": "arn:aws:iam::123456789012:root"
        },
        {
            "name": "serviceLongArnFormat",
            "value": "enabled",
            "principalArn": "arn:aws:iam::123456789012:root"
        },
        {
            "name": "taskLongArnFormat",
            "value": "enabled",
            "principalArn": "arn:aws:iam::123456789012:root"
        }
    ]
}
```
For more information, see [Access Amazon ECS features with account settings](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-account-settings.html) in the *Amazon ECS Developer Guide*.
Example 2: To view the account settings for a specific IAM user or IAM role
The following list-account-settings example displays the account settings for the specified IAM user or IAM role.

```
aws ecs list-account-settings \
    --principal-arn {{arn:aws:iam::123456789012:user/MyUser}}
```
Output:

```
{
    "settings": [
        {
            "name": "serviceLongArnFormat",
            "value": "enabled",
            "principalArn": "arn:aws:iam::123456789012:user/MyUser"
        }
    ]
}
```
For more information, see [Access Amazon ECS features with account settings](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-account-settings.html) in the *Amazon ECS Developer Guide*.
+  For API details, see [ListAccountSettings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/list-account-settings.html) in *AWS CLI Command Reference*.

## list-attributes

<a name="ecs_ListAttributes_cli_topic"></a>

The following code example shows how to use list-attributes.

AWS CLI
To list the container instances that contain a specific attribute
The following list-attributes example lists the attributes for container instances that have the stack=production attribute in the default cluster.

```
aws ecs list-attributes \
    --target-type {{container-instance}} \
    --attribute-name {{stack}} \
    --attribute-value {{production}} \
    --cluster {{default}}
```
Output:

```
{
    "attributes": [
        {
            "name": "stack",
            "targetId": "arn:aws:ecs:us-west-2:123456789012:container-instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "value": "production"
        }
    ]
}
```
For more information, see [Amazon ECS Container Agent Configuration](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-agent-config.html) in the *Amazon ECS Developer Guide*.
+  For API details, see [ListAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/list-attributes.html) in *AWS CLI Command Reference*.

## list-clusters

<a name="ecs_ListClusters_cli_topic"></a>

The following code example shows how to use list-clusters.

AWS CLI
To list your available clusters
The following list-clusters example lists all of the available clusters.

```
aws ecs list-clusters
```
Output:

```
{
    "clusterArns": [
        "arn:aws:ecs:us-west-2:123456789012:cluster/MyECSCluster1",
        "arn:aws:ecs:us-west-2:123456789012:cluster/AnotherECSCluster"
    ]
}
```
For more information, see [Amazon ECS clusters](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/clusters.html) in the *Amazon ECS Developer Guide*.
+  For API details, see [ListClusters](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/list-clusters.html) in *AWS CLI Command Reference*.
