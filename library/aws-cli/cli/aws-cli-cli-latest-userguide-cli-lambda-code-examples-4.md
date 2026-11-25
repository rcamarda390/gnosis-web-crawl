---
title: "Lambda examples using AWS CLI: delete-function"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lambda_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lambda examples using AWS CLI: delete-function."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lambda-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lambda-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lambda-code-examples-5.md
---

# Lambda examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lambda_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lambda examples using AWS CLI: delete-function.

## delete-function

<a name="lambda_DeleteFunction_cli_topic"></a>

The following code example shows how to use delete-function.

AWS CLI
Example 1: To delete a Lambda function by function name
The following delete-function example deletes the Lambda function named my-function by specifying the function's name.

```
aws lambda delete-function \
    --function-name {{my-function}}
```
This command produces no output.
Example 2: To delete a Lambda function by function ARN
The following delete-function example deletes the Lambda function named my-function by specifying the function's ARN.

```
aws lambda delete-function \
    --function-name {{arn:aws:lambda:us-west-2:123456789012:function:my-function}}
```
This command produces no output.
Example 3: To delete a Lambda function by partial function ARN
The following delete-function example deletes the Lambda function named my-function by specifying the function's partial ARN.

```
aws lambda delete-function \
    --function-name {{123456789012:function:my-function}}
```
This command produces no output.
For more information, see [AWS Lambda Function Configuration](https://docs.aws.amazon.com/lambda/latest/dg/resource-model.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [DeleteFunction](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/delete-function.html) in *AWS CLI Command Reference*.

## delete-layer-version

<a name="lambda_DeleteLayerVersion_cli_topic"></a>

The following code example shows how to use delete-layer-version.

AWS CLI
To delete a version of a Lambda layer
The following delete-layer-version example deletes version 2 of the layer named my-layer.

```
aws lambda delete-layer-version \
    --layer-name {{my-layer}} \
    --version-number {{2}}
```
This command produces no output.
For more information, see [AWS Lambda Layers](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [DeleteLayerVersion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/delete-layer-version.html) in *AWS CLI Command Reference*.

## delete-provisioned-concurrency-config

<a name="lambda_DeleteProvisionedConcurrencyConfig_cli_topic"></a>

The following code example shows how to use delete-provisioned-concurrency-config.

AWS CLI
To delete a provisioned concurrency configuration
The following delete-provisioned-concurrency-config example deletes the provisioned concurrency configuration for the GREEN alias of the specified function.

```
aws lambda delete-provisioned-concurrency-config \
    --function-name {{my-function}} \
    --qualifier {{GREEN}}
```
This command produces no output.
For more information, see [Configuring provisioned concurrency for an Event Function](https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [DeleteProvisionedConcurrencyConfig](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/delete-provisioned-concurrency-config.html) in *AWS CLI Command Reference*.

## get-account-settings

<a name="lambda_GetAccountSettings_cli_topic"></a>

The following code example shows how to use get-account-settings.

AWS CLI
To retrieve details about your account in an AWS Region
The following get-account-settings example displays the Lambda limits and usage information for your account.

```
aws lambda get-account-settings
```
Output:

```
{
    "AccountLimit": {
        "CodeSizeUnzipped": 262144000,
        "UnreservedConcurrentExecutions": 1000,
        "ConcurrentExecutions": 1000,
        "CodeSizeZipped": 52428800,
        "TotalCodeSize": 80530636800
    },
    "AccountUsage": {
        "FunctionCount": 4,
        "TotalCodeSize": 9426
    }
}
```
For more information, see [AWS Lambda Limits](https://docs.aws.amazon.com/lambda/latest/dg/limits.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [GetAccountSettings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/get-account-settings.html) in *AWS CLI Command Reference*.
