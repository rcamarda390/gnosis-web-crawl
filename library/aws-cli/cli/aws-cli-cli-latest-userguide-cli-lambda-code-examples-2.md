---
title: "Lambda examples using AWS CLI: create-event-source-mapping"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lambda_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lambda examples using AWS CLI: create-event-source-mapping."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lambda-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lambda-code-examples-3.md
---

# Lambda examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lambda_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lambda examples using AWS CLI: create-event-source-mapping.

## create-event-source-mapping

<a name="lambda_CreateEventSourceMapping_cli_topic"></a>

The following code example shows how to use create-event-source-mapping.

AWS CLI
To create a mapping between an event source and an AWS Lambda function
The following create-event-source-mapping example creates a mapping between an SQS queue and the my-function Lambda function.

```
aws lambda create-event-source-mapping \
    --function-name {{my-function}} \
    --batch-size {{5}} \
    --event-source-arn {{arn:aws:sqs:us-west-2:123456789012:mySQSqueue}}
```
Output:

```
{
    "UUID": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "StateTransitionReason": "USER_INITIATED",
    "LastModified": 1569284520.333,
    "BatchSize": 5,
    "State": "Creating",
    "FunctionArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function",
    "EventSourceArn": "arn:aws:sqs:us-west-2:123456789012:mySQSqueue"
}
```
For more information, see [AWS Lambda Event Source Mapping](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [CreateEventSourceMapping](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/create-event-source-mapping.html) in *AWS CLI Command Reference*.

## create-function

<a name="lambda_CreateFunction_cli_topic"></a>

The following code example shows how to use create-function.

AWS CLI
To create a Lambda function
The following create-function example creates a Lambda function named my-function.

```
aws lambda create-function \
    --function-name {{my-function}} \
    --runtime {{nodejs22.x}} \
    --zip-file {{fileb://my-function.zip}} \
    --handler {{my-function.handler}} \
    --role {{arn:aws:iam::123456789012:role/service-role/MyTestFunction-role-tges6bf4}}
```
Contents of my-function.zip:

```
This file is a deployment package that contains your function code and any dependencies.
```
Output:

```
{
    "TracingConfig": {
        "Mode": "PassThrough"
    },
    "CodeSha256": "PFn4S+er27qk+UuZSTKEQfNKG/XNn7QJs90mJgq6oH8=",
    "FunctionName": "my-function",
    "CodeSize": 308,
    "RevisionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "MemorySize": 128,
    "FunctionArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function",
    "Version": "$LATEST",
    "Role": "arn:aws:iam::123456789012:role/service-role/MyTestFunction-role-zgur6bf4",
    "Timeout": 3,
    "LastModified": "2025-10-14T22:26:11.234+0000",
    "Handler": "my-function.handler",
    "Runtime": "nodejs22.x",
    "Description": ""
}
```
For more information, see [Configure Lambda function memory](https://docs.aws.amazon.com/lambda/latest/dg/configuration-memory.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [CreateFunction](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/create-function.html) in *AWS CLI Command Reference*.

## delete-alias

<a name="lambda_DeleteAlias_cli_topic"></a>

The following code example shows how to use delete-alias.

AWS CLI
To delete an alias of a Lambda function
The following delete-alias example deletes the alias named LIVE from the my-function Lambda function.

```
aws lambda delete-alias \
    --function-name {{my-function}} \
    --name {{LIVE}}
```
This command produces no output.
For more information, see [Configuring AWS Lambda Function Aliases](https://docs.aws.amazon.com/lambda/latest/dg/aliases-intro.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [DeleteAlias](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/delete-alias.html) in *AWS CLI Command Reference*.
