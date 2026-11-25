---
title: "Lambda examples using AWS CLI: list-aliases"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lambda_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lambda examples using AWS CLI: list-aliases."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lambda-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lambda-code-examples-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lambda-code-examples-11.md
---

# Lambda examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lambda_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lambda examples using AWS CLI: list-aliases.

## list-aliases

<a name="lambda_ListAliases_cli_topic"></a>

The following code example shows how to use list-aliases.

AWS CLI
To retrieve the list of aliases for a Lambda function
The following list-aliases example displays a list of the aliases for the my-function Lambda function.

```
aws lambda list-aliases \
    --function-name {{my-function}}
```
Output:

```
{
    "Aliases": [
        {
            "AliasArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function:BETA",
            "RevisionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "FunctionVersion": "2",
            "Name": "BETA",
            "Description": "alias for beta version of function"
        },
        {
            "AliasArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function:LIVE",
            "RevisionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "FunctionVersion": "1",
            "Name": "LIVE",
            "Description": "alias for live version of function"
        }
    ]
}
```
For more information, see [Configuring AWS Lambda Function Aliases](https://docs.aws.amazon.com/lambda/latest/dg/aliases-intro.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [ListAliases](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/list-aliases.html) in *AWS CLI Command Reference*.

## list-event-source-mappings

<a name="lambda_ListEventSourceMappings_cli_topic"></a>

The following code example shows how to use list-event-source-mappings.

AWS CLI
To list the event source mappings for a function
The following list-event-source-mappings example displays a list of the event source mappings for the my-function Lambda function.

```
aws lambda list-event-source-mappings \
    --function-name {{my-function}}
```
Output:

```
{
    "EventSourceMappings": [
        {
            "UUID": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "StateTransitionReason": "USER_INITIATED",
            "LastModified": 1569284520.333,
            "BatchSize": 5,
            "State": "Enabled",
            "FunctionArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function",
            "EventSourceArn": "arn:aws:sqs:us-west-2:123456789012:mySQSqueue"
        }
    ]
}
```
For more information, see [AWS Lambda Event Source Mapping](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [ListEventSourceMappings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/list-event-source-mappings.html) in *AWS CLI Command Reference*.

## list-function-event-invoke-configs

<a name="lambda_ListFunctionEventInvokeConfigs_cli_topic"></a>

The following code example shows how to use list-function-event-invoke-configs.

AWS CLI
To view a list of asynchronous invocation configurations
The following list-function-event-invoke-configs example lists the asynchronous invocation configurations for the specified function.

```
aws lambda list-function-event-invoke-configs \
    --function-name {{my-function}}
```
Output:

```
{
    "FunctionEventInvokeConfigs": [
        {
            "LastModified": 1577824406.719,
            "FunctionArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function:GREEN",
            "MaximumRetryAttempts": 2,
            "MaximumEventAgeInSeconds": 1800
        },
        {
            "LastModified": 1577824396.653,
            "FunctionArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function:BLUE",
            "MaximumRetryAttempts": 0,
            "MaximumEventAgeInSeconds": 3600
        }
    ]
}
```
For more information, see [Configuring error handling settings for Lambda asynchronous invocations](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-configuring.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [ListFunctionEventInvokeConfigs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/list-function-event-invoke-configs.html) in *AWS CLI Command Reference*.
