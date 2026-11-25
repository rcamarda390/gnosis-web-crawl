---
title: "EventBridge examples using AWS CLI: list-rule-names-by-target"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_eventbridge_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use EventBridge examples using AWS CLI: list-rule-names-by-target."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eventbridge-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eventbridge-code-examples-3.md
---

# EventBridge examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_eventbridge_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use EventBridge examples using AWS CLI: list-rule-names-by-target.

## list-rule-names-by-target

<a name="eventbridge_ListRuleNamesByTarget_cli_topic"></a>

The following code example shows how to use list-rule-names-by-target.

AWS CLI
To display all the rules that have a specified target
The following list-rule-names-by-target example displays all rules that have the Lambda function named MyFunctionName as the target.

```
aws events list-rule-names-by-target \
    --target-arn {{"arn:aws:lambda:us-west-2:123456789012:function:MyFunctionName"}}
```
Output:

```
{
    "RuleNames": [
        "DailyLambdaFunction"
    ]
}
```
For more information, see [Event bus targets in Amazon EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-targets.html) in the *Amazon EventBridge User Guide*.
+  For API details, see [ListRuleNamesByTarget](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/events/list-rule-names-by-target.html) in *AWS CLI Command Reference*.

## list-rules

<a name="eventbridge_ListRules_cli_topic"></a>

The following code example shows how to use list-rules.

AWS CLI
Example 1: To display a list of all CloudWatch Events rules
The following list-rules example displays all CloudWatch Events rules in the region.

```
aws events list-rules
```
Output:

```
{
    "Rules": [
        {
            "Name": "DailyLambdaFunction",
            "Arn": "arn:aws:events:us-west-2:123456789012:rule/DailyLambdaFunction",
            "State": "ENABLED",
            "ScheduleExpression": "cron(0 9 * * ? *)",
            "EventBusName": "default"
        },
        {
            "Name": "EC2InstanceStateChanges",
            "Arn": "arn:aws:events:us-west-2:123456789012:rule/EC2InstanceStateChanges",
            "EventPattern": "{\"source\":[\"aws.ec2\"],\"detail-type\":[\"EC2 Instance State-change Notification\"]}",
            "State": "ENABLED",
            "RoleArn": "arn:aws:iam::123456789012:role/MyRoleForThisRule",
            "EventBusName": "default"
        }
    ]
}
```
Example 2: To display a list of CloudWatch Events rules beginning with a certain string
The following list-rules example displays all CloudWatch Events rules in the region that have a name starting with Daily.

```
aws events list-rules \
    --name-prefix {{"Daily"}}
```
Output:

```
{
    "Rules": [
        {
            "Name": "DailyLambdaFunction",
            "Arn": "arn:aws:events:us-west-2:123456789012:rule/DailyLambdaFunction",
            "State": "ENABLED",
            "ScheduleExpression": "cron(0 9 * * ? *)",
            "EventBusName": "default"
        }
    ]
}
```
For more information, see [Rules in Amazon EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rules.html) in the *Amazon EventBridge User Guide*.
+  For API details, see [ListRules](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/events/list-rules.html) in *AWS CLI Command Reference*.

## list-targets-by-rule

<a name="eventbridge_ListTargetsByRule_cli_topic"></a>

The following code example shows how to use list-targets-by-rule.

AWS CLI
To display all the targets for a CloudWatch Events rule
The following list-targets-by-rule example displays all the targets of the rule named DailyLambdaFunction.

```
aws events list-targets-by-rule \
    --rule {{"DailyLambdaFunction"}}
```
Output:

```
{
    "Targets": [
        {
            "Id": "1",
            "Arn": "arn:aws:lambda:us-west-2:123456789012:function:MyFunctionName"
        }
    ]
}
```
For more information, see [Event bus targets in Amazon EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-targets.html) in the *Amazon EventBridge User Guide*.
+  For API details, see [ListTargetsByRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/events/list-targets-by-rule.html) in *AWS CLI Command Reference*.
