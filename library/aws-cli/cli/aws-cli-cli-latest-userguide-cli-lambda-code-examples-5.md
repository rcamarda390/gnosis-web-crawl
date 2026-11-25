---
title: "Lambda examples using AWS CLI: get-alias"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lambda_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lambda examples using AWS CLI: get-alias."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lambda-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lambda-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lambda-code-examples-6.md
---

# Lambda examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lambda_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lambda examples using AWS CLI: get-alias.

## get-alias

<a name="lambda_GetAlias_cli_topic"></a>

The following code example shows how to use get-alias.

AWS CLI
To retrieve details about a function alias
The following get-alias example displays details for the alias named LIVE on the my-function Lambda function.

```
aws lambda get-alias \
    --function-name {{my-function}} \
    --name {{LIVE}}
```
Output:

```
{
    "FunctionVersion": "3",
    "Name": "LIVE",
    "AliasArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function:LIVE",
    "RevisionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "Description": "alias for live version of function"
}
```
For more information, see [Configuring AWS Lambda Function Aliases](https://docs.aws.amazon.com/lambda/latest/dg/aliases-intro.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [GetAlias](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/get-alias.html) in *AWS CLI Command Reference*.

## get-event-source-mapping

<a name="lambda_GetEventSourceMapping_cli_topic"></a>

The following code example shows how to use get-event-source-mapping.

AWS CLI
To retrieve details about an event source mapping
The following get-event-source-mapping example displays the details for the mapping between an SQS queue and the my-function Lambda function.

```
aws lambda get-event-source-mapping \
    --uuid {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
Output:

```
{
    "UUID": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "StateTransitionReason": "USER_INITIATED",
    "LastModified": 1569284520.333,
    "BatchSize": 5,
    "State": "Enabled",
    "FunctionArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function",
    "EventSourceArn": "arn:aws:sqs:us-west-2:123456789012:mySQSqueue"
}
```
For more information, see [AWS Lambda Event Source Mapping](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [GetEventSourceMapping](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/get-event-source-mapping.html) in *AWS CLI Command Reference*.

## get-function-concurrency

<a name="lambda_GetFunctionConcurrency_cli_topic"></a>

The following code example shows how to use get-function-concurrency.

AWS CLI
To view the reserved concurrency setting for a function
The following get-function-concurrency example retrieves the reserved concurrency setting for the specified function.

```
aws lambda get-function-concurrency \
    --function-name {{my-function}}
```
Output:

```
{
    "ReservedConcurrentExecutions": 250
}
```
For more information, see [Configuring reserved concurrency for an Event Function](https://docs.aws.amazon.com/lambda/latest/dg/configuration-concurrency.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [GetFunctionConcurrency](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/get-function-concurrency.html) in *AWS CLI Command Reference*.
