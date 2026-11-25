---
title: "Amazon ECS examples using AWS CLI: create-task-set"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECS examples using AWS CLI: create-task-set."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-9.md
---

# Amazon ECS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECS examples using AWS CLI: create-task-set.

## create-task-set

<a name="ecs_CreateTaskSet_cli_topic"></a>

The following code example shows how to use create-task-set.

AWS CLI
To create a task set
The following create-task-set example creates a task set in a service that uses an external deployment controller.

```
aws ecs create-task-set \
    --cluster {{MyCluster}} \
    --service {{MyService}} \
    --task-definition {{MyTaskDefinition:2}} \
    --network-configuration {{"awsvpcConfiguration={subnets=[subnet-12344321],securityGroups=[sg-12344321]}"}}
```
Output:

```
{
    "taskSet": {
        "id": "ecs-svc/1234567890123456789",
        "taskSetArn": "arn:aws:ecs:us-west-2:123456789012:task-set/MyCluster/MyService/ecs-svc/1234567890123456789",
        "status": "ACTIVE",
        "taskDefinition": "arn:aws:ecs:us-west-2:123456789012:task-definition/MyTaskDefinition:2",
        "computedDesiredCount": 0,
        "pendingCount": 0,
        "runningCount": 0,
        "createdAt": 1557128360.711,
        "updatedAt": 1557128360.711,
        "launchType": "EC2",
        "networkConfiguration": {
            "awsvpcConfiguration": {
                "subnets": [
                    "subnet-12344321"
                ],
                "securityGroups": [
                    "sg-12344321"
                ],
                "assignPublicIp": "DISABLED"
            }
        },
        "loadBalancers": [],
        "serviceRegistries": [],
        "scale": {
            "value": 0.0,
            "unit": "PERCENT"
        },
        "stabilityStatus": "STABILIZING",
        "stabilityStatusAt": 1557128360.711
    }
}
```
For more information, see [Deploy Amazon ECS services using a third-party controller](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-type-external.html) in the *Amazon ECS Developer Guide*.
+  For API details, see [CreateTaskSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/create-task-set.html) in *AWS CLI Command Reference*.

## delete-account-setting

<a name="ecs_DeleteAccountSetting_cli_topic"></a>

The following code example shows how to use delete-account-setting.

AWS CLI
To delete the account settings for a specific IAM user or IAM role
The following delete-account-setting example deletes the account settings for the specific IAM user or IAM role.

```
aws ecs delete-account-setting \
    --name {{serviceLongArnFormat}} \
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
For more information, see [Access Amazon ECS features with account settings](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-account-settings.html) in the *Amazon ECS Developer Guide*.
+  For API details, see [DeleteAccountSetting](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/delete-account-setting.html) in *AWS CLI Command Reference*.

## delete-attributes

<a name="ecs_DeleteAttributes_cli_topic"></a>

The following code example shows how to use delete-attributes.

AWS CLI
To delete one or more custom attributes from an Amazon ECS resource
The following delete-attributes example deletes an attribute with the name stack from a container instance.

```
aws ecs delete-attributes \
    --attributes {{name=stack,targetId=arn:aws:ecs:us-west-2:123456789012:container-instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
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
+  For API details, see [DeleteAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/delete-attributes.html) in *AWS CLI Command Reference*.
