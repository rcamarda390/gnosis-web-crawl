---
title: "Lambda examples using AWS CLI: get-provisioned-concurrency-config"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lambda_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lambda examples using AWS CLI: get-provisioned-concurrency-config."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lambda-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lambda-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lambda-code-examples-10.md
---

# Lambda examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lambda_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lambda examples using AWS CLI: get-provisioned-concurrency-config.

## get-provisioned-concurrency-config

<a name="lambda_GetProvisionedConcurrencyConfig_cli_topic"></a>

The following code example shows how to use get-provisioned-concurrency-config.

AWS CLI
To view a provisioned concurrency configuration
The following get-provisioned-concurrency-config example displays details for the provisioned concurrency configuration for the BLUE alias of the specified function.

```
aws lambda get-provisioned-concurrency-config \
    --function-name {{my-function}} \
    --qualifier {{BLUE}}
```
Output:

```
{
    "RequestedProvisionedConcurrentExecutions": 100,
    "AvailableProvisionedConcurrentExecutions": 100,
    "AllocatedProvisionedConcurrentExecutions": 100,
    "Status": "READY",
    "LastModified": "2019-12-31T20:28:49+0000"
}
```
For more information, see [Configuring provisioned concurrency for an Event Function](https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [GetProvisionedConcurrencyConfig](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/get-provisioned-concurrency-config.html) in *AWS CLI Command Reference*.

## invoke

<a name="lambda_Invoke_cli_topic"></a>

The following code example shows how to use invoke.

AWS CLI
Example 1: To invoke a Lambda function synchronously
The following invoke example invokes the my-function function synchronously. The cli-binary-format option is required if you're using AWS CLI version 2. For more information, see [AWS CLI supported global command line options](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-options.md) in the *AWS Command Line Interface User Guide*.

```
aws lambda invoke {{response.json}} \
    --function-name {{my-function}} \
    --cli-binary-format {{raw-in-base64-out}} \
    --payload '{{{ "name": "Bob" }}}'
```
Output:

```
{
    "ExecutedVersion": "$LATEST",
    "StatusCode": 200
}
```
For more information, see [Invoke a Lambda function synchronously](https://docs.aws.amazon.com/lambda/latest/dg/invocation-sync.html) in the *AWS Lambda Developer Guide*.
Example 2: To invoke a Lambda function asynchronously
The following invoke example invokes the my-function function asynchronously. The cli-binary-format option is required if you're using AWS CLI version 2. For more information, see [AWS CLI supported global command line options](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-options.md) in the *AWS Command Line Interface User Guide*.

```
aws lambda invoke {{response.json}} \
    --function-name {{my-function}} \
    --invocation-type {{Event}} \
    --cli-binary-format {{raw-in-base64-out}} \
    --payload '{{{ "name": "Bob" }}}'
```
Output:

```
{
    "StatusCode": 202
}
```
For more information, see [Invoking a Lambda function asynchronously](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [Invoke](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/invoke.html) in *AWS CLI Command Reference*.
