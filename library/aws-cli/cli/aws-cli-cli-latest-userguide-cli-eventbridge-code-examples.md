---
title: "EventBridge examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_eventbridge_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use EventBridge examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eventbridge-code-examples-2.md
---

# EventBridge examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_eventbridge_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use EventBridge examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with EventBridge.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## delete-rule

<a name="eventbridge_DeleteRule_cli_topic"></a>

The following code example shows how to use delete-rule.

AWS CLI
To delete a CloudWatch Events rule
The following delete-rule example deletes the rule named EC2InstanceStateChanges.

```
aws events delete-rule \
    --name {{"EC2InstanceStateChanges"}}
```
This command produces no output.
For more information, see [Disabling or deleting a rule in Amazon EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-delete-rule.html) in the *Amazon EventBridge User Guide*.
+  For API details, see [DeleteRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/events/delete-rule.html) in *AWS CLI Command Reference*.

## describe-rule

<a name="eventbridge_DescribeRule_cli_topic"></a>

The following code example shows how to use describe-rule.

AWS CLI
To display information about a CloudWatch Events rule
The following describe-rule example displays information about the rule named DailyLambdaFunction.

```
aws events describe-rule \
    --name {{"DailyLambdaFunction"}}
```
Output:

```
{
    "Name": "DailyLambdaFunction",
    "Arn": "arn:aws:events:us-west-2:123456789012:rule/DailyLambdaFunction",
    "ScheduleExpression": "cron(0 9 * * ? *)",
    "State": "ENABLED",
    "EventBusName": "default",
    "CreatedBy": "123456789012"
}
```
For more information, see [Rules in Amazon EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rules.html) in the *Amazon EventBridge User Guide*.
+  For API details, see [DescribeRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/events/describe-rule.html) in *AWS CLI Command Reference*.

## disable-rule

<a name="eventbridge_DisableRule_cli_topic"></a>

The following code example shows how to use disable-rule.

AWS CLI
To disable a CloudWatch Events rule
The following disable-rule example disables the rule named DailyLambdaFunction. The rule is not deleted.

```
aws events disable-rule \
    --name {{"DailyLambdaFunction"}}
```
This command produces no output.
For more information, see [Disabling or deleting a rule in Amazon EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-delete-rule.html) in the *Amazon EventBridge User Guide*.
+  For API details, see [DisableRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/events/disable-rule.html) in *AWS CLI Command Reference*.

## enable-rule

<a name="eventbridge_EnableRule_cli_topic"></a>

The following code example shows how to use enable-rule.

AWS CLI
To enable a CloudWatch Events rule
The following enable-rule example enables the rule named DailyLambdaFunction, which had been previously disabled.

```
aws events enable-rule \
    --name {{"DailyLambdaFunction"}}
```
This command produces no output.
For more information, see [Rules in Amazon EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rules.html) in the *Amazon EventBridge User Guide*.
+  For API details, see [EnableRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/events/enable-rule.html) in *AWS CLI Command Reference*.
