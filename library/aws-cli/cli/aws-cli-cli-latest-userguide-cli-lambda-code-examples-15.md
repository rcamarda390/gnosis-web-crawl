---
title: "Lambda examples using AWS CLI: put-function-concurrency"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lambda_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lambda examples using AWS CLI: put-function-concurrency."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lambda-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lambda-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lambda-code-examples-16.md
---

# Lambda examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lambda_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lambda examples using AWS CLI: put-function-concurrency.

## put-function-concurrency

<a name="lambda_PutFunctionConcurrency_cli_topic"></a>

The following code example shows how to use put-function-concurrency.

AWS CLI
To configure a reserved concurrency limit for a function
The following put-function-concurrency example configures 100 reserved concurrent executions for the my-function function.

```
aws lambda put-function-concurrency \
    --function-name  {{my-function}}  \
    --reserved-concurrent-executions {{100}}
```
Output:

```
{
    "ReservedConcurrentExecutions": 100
}
```
For more information, see [Reserving Concurrency for a Lambda Function](https://docs.aws.amazon.com/lambda/latest/dg/per-function-concurrency.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [PutFunctionConcurrency](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/put-function-concurrency.html) in *AWS CLI Command Reference*.

## put-function-event-invoke-config

<a name="lambda_PutFunctionEventInvokeConfig_cli_topic"></a>

The following code example shows how to use put-function-event-invoke-config.

AWS CLI
To configure error handling for asynchronous invocation
The following put-function-event-invoke-config example sets a maximum event age of one hour and disables retries for the specified function.

```
aws lambda put-function-event-invoke-config \
    --function-name {{my-function}} \
    --maximum-event-age-in-seconds {{3600}} \
    --maximum-retry-attempts {{0}}
```
Output:

```
{
    "LastModified": 1573686021.479,
    "FunctionArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function:$LATEST",
    "MaximumRetryAttempts": 0,
    "MaximumEventAgeInSeconds": 3600,
    "DestinationConfig": {
        "OnSuccess": {},
        "OnFailure": {}
    }
}
```
For more information, see [Configuring error handling settings for Lambda asynchronous invocations](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-configuring.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [PutFunctionEventInvokeConfig](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/put-function-event-invoke-config.html) in *AWS CLI Command Reference*.

## put-provisioned-concurrency-config

<a name="lambda_PutProvisionedConcurrencyConfig_cli_topic"></a>

The following code example shows how to use put-provisioned-concurrency-config.

AWS CLI
To allocate provisioned concurrency
The following put-provisioned-concurrency-config example allocates 100 provisioned concurrency for the BLUE alias of the specified function.

```
aws lambda put-provisioned-concurrency-config \
    --function-name {{my-function}} \
    --qualifier {{BLUE}} \
    --provisioned-concurrent-executions {{100}}
```
Output:

```
{
    "RequestedProvisionedConcurrentExecutions": 100,
    "AllocatedProvisionedConcurrentExecutions": 0,
    "Status": "IN_PROGRESS",
    "LastModified": "2019-11-21T19:32:12+0000"
}
```
For more information, see [Configuring provisioned concurrency for an Event Function](https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [PutProvisionedConcurrencyConfig](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/put-provisioned-concurrency-config.html) in *AWS CLI Command Reference*.

## remove-layer-version-permission

<a name="lambda_RemoveLayerVersionPermission_cli_topic"></a>

The following code example shows how to use remove-layer-version-permission.

AWS CLI
To delete layer-version permissions
The following remove-layer-version-permission example deletes permission for an account to configure a layer version.

```
aws lambda remove-layer-version-permission \
    --layer-name {{my-layer}} \
    --statement-id {{xaccount}} \
    --version-number {{1}}
```
This command produces no output.
For more information, see [AWS Lambda Layers](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [RemoveLayerVersionPermission](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/remove-layer-version-permission.html) in *AWS CLI Command Reference*.
