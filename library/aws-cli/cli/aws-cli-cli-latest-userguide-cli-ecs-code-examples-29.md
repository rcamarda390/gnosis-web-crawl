---
title: "Amazon ECS examples using AWS CLI: monitor-express-gateway-service"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECS examples using AWS CLI: monitor-express-gateway-service."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-28.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-30.md
---

# Amazon ECS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECS examples using AWS CLI: monitor-express-gateway-service.

## monitor-express-gateway-service

<a name="ecs_MonitorExpressGatewayService_cli_topic"></a>

The following code example shows how to use monitor-express-gateway-service.

AWS CLI
Example 1: To monitor an Express Gateway Service deployment
The following monitor-express-gateway-service example monitors an Express Gateway Service deployment, showing all resources associated with the service.

```
aws ecs monitor-express-gateway-service \
    --service-arn {{arn:aws:ecs:us-west-2:123456789012:service/my-cluster/my-express-gateway-service}}
```
This command produces no output. It displays an interactive monitoring interface.
For more information, see [Express Gateway Service](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/express-service-overview.html) in the *Amazon Elastic Container Service Developer Guide*.
Example 2: To monitor only resources that changed in the latest deployment
The following monitor-express-gateway-service example monitors an Express Gateway Service but only shows resources that have changed in the most recent deployment.

```
aws ecs monitor-express-gateway-service \
    --service-arn {{arn:aws:ecs:us-west-2:123456789012:service/my-cluster/my-express-gateway-service}} \
    --resource-view {{DEPLOYMENT}}
```
This command produces no output. It displays an interactive monitoring interface.
For more information, see [Express Gateway Service](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/express-service-overview.html) in the *Amazon Elastic Container Service Developer Guide*.
Example 3: To monitor with a custom timeout
The following monitor-express-gateway-service example monitors an Express Gateway Service with a timeout of 60 minutes instead of the default 30 minutes.

## monitor-express-gateway-service (cont. 1)

```
aws ecs monitor-express-gateway-service \
    --service-arn {{my-express-gateway-service}} \
    --timeout {{60}}
```
This command produces no output. It displays an interactive monitoring interface. The interface provides the following controls:
Press up / down keys to scroll up or down through the resource listPress q to quit the monitoring sessionStatus bar shows a spinner indicating active monitoring
The command requires a terminal (TTY) and will continue monitoring until manually stopped by the user or the timeout is reached.
For more information, see [Express Gateway Service](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/express-service-overview.html) in the *Amazon Elastic Container Service Developer Guide*.
+  For API details, see [MonitorExpressGatewayService](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/monitor-express-gateway-service.html) in *AWS CLI Command Reference*.

## put-account-setting-default

<a name="ecs_PutAccountSettingDefault_cli_topic"></a>

The following code example shows how to use put-account-setting-default.

AWS CLI
To modify the default account settings
The following put-account-setting-default example modifies the default account setting for all IAM users or roles on your account. These changes apply to the entire AWS account unless an IAM user or role explicitly overrides these settings for themselves.

```
aws ecs put-account-setting-default \
    --name {{serviceLongArnFormat}} \
    --value {{enabled}}
```
Output:

```
{
    "setting": {
        "name": "serviceLongArnFormat",
        "value": "enabled",
        "principalArn": "arn:aws:iam::123456789012:root"
    }
}
```
For more information, see [Access Amazon ECS features with account settings](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-account-settings.html) in the *Amazon ECS Developer Guide*.
+  For API details, see [PutAccountSettingDefault](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecs/put-account-setting-default.html) in *AWS CLI Command Reference*.
