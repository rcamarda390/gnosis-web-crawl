---
title: "Lambda examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lambda_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lambda examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lambda-code-examples-2.md
---

# Lambda examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lambda_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lambda examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Lambda.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## add-layer-version-permission

<a name="lambda_AddLayerVersionPermission_cli_topic"></a>

The following code example shows how to use add-layer-version-permission.

AWS CLI
To add permissions to a layer version
The following add-layer-version-permission example grants permission for the specified account to use version 1 of the layer my-layer.

```
aws lambda add-layer-version-permission \
    --layer-name {{my-layer}} \
    --statement-id {{xaccount}} \
    --action {{lambda:GetLayerVersion}}  \
    --principal {{123456789111}} \
    --version-number {{1}}
```
Output:

```
{
    "RevisionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "Statement": "{\"Sid\":\"xaccount\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789111:root\"},\"Action\":\"lambda:GetLayerVersion\",\"Resource\":\"arn:aws:lambda:us-west-2:123456789012:layer:my-layer:1\"}"
}
```
For more information, see [AWS Lambda Layers](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [AddLayerVersionPermission](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/add-layer-version-permission.html) in *AWS CLI Command Reference*.

## add-permission

<a name="lambda_AddPermission_cli_topic"></a>

The following code example shows how to use add-permission.

AWS CLI
To add permissions to an existing Lambda function
The following add-permission example grants the Amazon SNS service permission to invoke a function named my-function.

```
aws lambda add-permission \
    --function-name {{my-function}} \
    --action {{lambda:InvokeFunction}} \
    --statement-id {{sns}} \
    --principal {{sns.amazonaws.com}}
```
Output:

```
{
    "Statement": "{\"Sid\":\"sns\",\"Effect\":\"Allow\",\"Principal\":{\"Service\":\"sns.amazonaws.com\"},\"Action\":\"lambda:InvokeFunction\",\"Resource\":\"arn:aws:lambda:us-west-2:123456789012:function:my-function\"}"
}
```
For more information, see [Using Resource-based Policies for AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [AddPermission](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/add-permission.html) in *AWS CLI Command Reference*.

## create-alias

<a name="lambda_CreateAlias_cli_topic"></a>

The following code example shows how to use create-alias.

AWS CLI
To create an alias for a Lambda function
The following create-alias example creates an alias named LIVE that points to version 1 of the my-function Lambda function.

```
aws lambda create-alias \
    --function-name {{my-function}} \
    --description {{"alias for live version of function"}} \
    --function-version {{1}} \
    --name {{LIVE}}
```
Output:

```
{
    "FunctionVersion": "1",
    "Name": "LIVE",
    "AliasArn": "arn:aws:lambda:us-west-2:123456789012:function:my-function:LIVE",
    "RevisionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "Description": "alias for live version of function"
}
```
For more information, see [Configuring AWS Lambda Function Aliases](https://docs.aws.amazon.com/lambda/latest/dg/aliases-intro.html) in the *AWS Lambda Developer Guide*.
+  For API details, see [CreateAlias](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/create-alias.html) in *AWS CLI Command Reference*.
