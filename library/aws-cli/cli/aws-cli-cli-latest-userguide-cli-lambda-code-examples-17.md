---
title: "Lambda examples using AWS CLI: update-event-source-mapping"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lambda_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lambda examples using AWS CLI: update-event-source-mapping."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lambda-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lambda-code-examples-16.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lambda-code-examples-18.md
---

# Lambda examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lambda_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lambda examples using AWS CLI: update-event-source-mapping.

## update-event-source-mapping

<a name="lambda_UpdateEventSourceMapping_cli_topic"></a>

The following code example shows how to use update-event-source-mapping.

AWS CLI
To update the mapping between an event source and an AWS Lambda function
The following update-event-source-mapping example updates the batch size to 8 in the specified mapping.

```
aws lambda update-event-source-mapping \
    --uuid  {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --batch-size {{8}}
```
Output:

```
{
    "UUID": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "StateTransitionReason": "USER_INITIATED",
    "LastModified": 1569284520.333,
    "BatchSize": 8,
    "State": "Updating",
    "FunctionArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function",
    "EventSourceArn": "arn:aws:sqs:us-west-2:123456789012:mySQSqueue"
}
```
For more information, see [AWS Lambda Event Source Mapping](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [UpdateEventSourceMapping](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/update-event-source-mapping.html) in *AWS CLI Command Reference*.

## update-function-code

<a name="lambda_UpdateFunctionCode_cli_topic"></a>

The following code example shows how to use update-function-code.

AWS CLI
To update the code of a Lambda function
The following update-function-code example replaces the code of the unpublished ($LATEST) version of the my-function function with the contents of the specified zip file.

```
aws lambda update-function-code \
    --function-name  {{my-function}} \
    --zip-file {{fileb://my-function.zip}}
```
Output:

```
{
    "FunctionName": "my-function",
    "LastModified": "2019-09-26T20:28:40.438+0000",
    "RevisionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "MemorySize": 256,
    "Version": "$LATEST",
    "Role": "arn:aws:iam::123456789012:role/service-role/my-function-role-uy3l9qyq",
    "Timeout": 3,
    "Runtime": "nodejs10.x",
    "TracingConfig": {
        "Mode": "PassThrough"
    },
    "CodeSha256": "5tT2qgzYUHaqwR716pZ2dpkn/0J1FrzJmlKidWoaCgk=",
    "Description": "",
    "VpcConfig": {
        "SubnetIds": [],
        "VpcId": "",
        "SecurityGroupIds": []
    },
    "CodeSize": 304,
    "FunctionArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function",
    "Handler": "index.handler"
}
```
For more information, see [AWS Lambda Function Configuration](https://docs.aws.amazon.com/lambda/latest/dg/resource-model.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [UpdateFunctionCode](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/update-function-code.html) in *AWS CLI Command Reference*.
