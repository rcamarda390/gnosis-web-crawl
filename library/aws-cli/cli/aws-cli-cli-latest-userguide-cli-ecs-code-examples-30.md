---
title: "Amazon ECS examples using AWS CLI: put-account-setting"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECS examples using AWS CLI: put-account-setting."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-29.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-31.md
---

# Amazon ECS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECS examples using AWS CLI: put-account-setting.

## put-account-setting

<a name="ecs_PutAccountSetting_cli_topic"></a>

The following code example shows how to use put-account-setting.

AWS CLI
Example 1: To modify the account setting for your IAM user account
The following put-account-setting example sets the containerInsights account setting to enhanced for your IAM user account. This turns on Container Insights with enhanced observability.

```
aws ecs put-account-setting \
    --name {{containerInsights}} \
    --value {{enhanced}}
```
Output:

```
{
    "setting": {
        "name": "containerInsights",
        "value": "enhanced",
        "principalArn": "arn:aws:iam::123456789012:user/johndoe",
        "type": "user"
    }
}
```
For more information, see [Modifying Account Settings](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-modifying-longer-id-settings.html) in the *Amazon ECS Developer Guide*.
Example 2: To modify the account setting for a specified IAM user or IAM role
The following put-account-setting example modifies the serviceLongArnFormat account setting for the specified IAM user or IAM role.

```
aws ecs put-account-setting \
    --name {{serviceLongArnFormat}} \
    --value {{enabled}} \
    --principal-arn {{arn:aws:iam::123456789012:user/MyUser}}
```
Output:

```
{
    "setting": {
        "name": "serviceLongArnFormat",
        "value": "enabled",
        "principalArn": "arn:aws:iam::123456789012:user/MyUser"
    }
}
```
For more information, see [Modifying Account Settings](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-modifying-longer-id-settings.html) in the *Amazon ECS Developer Guide*.
+  For API details, see [PutAccountSetting](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/put-account-setting.html) in *AWS CLI Command Reference*.

## put-attributes

<a name="ecs_PutAttributes_cli_topic"></a>

The following code example shows how to use put-attributes.

AWS CLI
To create an attribute and associate it with an Amazon ECS resource
The following put-attributes example applies an attribute with the name stack and the value production to a container instance.

```
aws ecs put-attributes \
    --attributes {{name=stack,value=production,targetId=arn:aws:ecs:us-west-2:123456789012:container-instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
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
For more information, see [Define which container instances Amazon ECS uses for tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-placement-constraints.html) in the *Amazon ECS Developer Guide*.
+  For API details, see [PutAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/put-attributes.html) in *AWS CLI Command Reference*.
