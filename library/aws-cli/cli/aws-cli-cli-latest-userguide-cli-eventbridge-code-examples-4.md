---
title: "EventBridge examples using AWS CLI: put-targets"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_eventbridge_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use EventBridge examples using AWS CLI: put-targets."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eventbridge-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eventbridge-code-examples-3.md
---

# EventBridge examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_eventbridge_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use EventBridge examples using AWS CLI: put-targets.

## put-targets

<a name="eventbridge_PutTargets_cli_topic"></a>

The following code example shows how to use put-targets.

AWS CLI
To add targets for CloudWatch Events rules
The following put-targets example adds a Lambda function as the target of a rule.

```
aws events put-targets \
    --rule {{DailyLambdaFunction}} \
    --targets "Id"="1","Arn"="arn:aws:lambda:us-west-2:123456789012:function:MyFunctionName"
```
Output:

```
{
    "FailedEntryCount": 0,
    "FailedEntries": []
}
```
The following put-targets example sets an Amazon Kinesis stream as the target, so that events caught by this rule are relayed to the stream.

```
aws events put-targets \
    --rule {{EC2InstanceStateChanges}} \
    --targets "Id"="1","Arn"="arn:aws:kinesis:us-west-2:123456789012:stream/MyStream","RoleArn"="arn:aws:iam::123456789012:role/MyRoleForThisRule"
```
Output:

```
{
    "FailedEntryCount": 0,
    "FailedEntries": []
}
```
The following put-targets example sets two Amazon Kinesis streams as targets for one rule.

```
aws events put-targets \
    --rule {{DailyLambdaFunction}} \
    --targets "Id"="Target1","Arn"="arn:aws:kinesis:us-west-2:123456789012:stream/MyStream1","RoleArn"="arn:aws:iam::123456789012:role/ MyRoleToAccessLambda" "Id"="Target2"," Arn"="arn:aws:kinesis:us-west-2:123456789012:stream/MyStream2","RoleArn"="arn:aws:iam::123456789012:role/MyRoleToAccessLambda"
```
Output:

```
{
    "FailedEntryCount": 0,
    "FailedEntries": []
}
```
For more information, see [Event bus targets in Amazon EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-targets.html) in the *Amazon EventBridge User Guide*.
+  For API details, see [PutTargets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/events/put-targets.html) in *AWS CLI Command Reference*.

## remove-targets

<a name="eventbridge_RemoveTargets_cli_topic"></a>

The following code example shows how to use remove-targets.

AWS CLI
To remove a target for an event
The following remove-targets example removes the Amazon Kinesis stream named MyStream1 from being a target of the rule DailyLambdaFunction. When DailyLambdaFunction was created, this stream was set as a target with an ID of Target1.

```
aws events remove-targets \
    --rule {{"DailyLambdaFunction"}} \
    --ids {{"Target1"}}
```
Output:

```
{
    "FailedEntryCount": 0,
    "FailedEntries": []
}
```
For more information, see [Event bus targets in Amazon EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-targets.html) in the *Amazon EventBridge User Guide*.
+  For API details, see [RemoveTargets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/events/remove-targets.html) in *AWS CLI Command Reference*.

## test-event-pattern

<a name="eventbridge_TestEventPattern_cli_topic"></a>

The following code example shows how to use test-event-pattern.

AWS CLI
To check whether an event pattern matches a specified event
The following test-event-pattern example tests whether the pattern source:com.mycompany.myapp matches the specified event. In this example, the output would be true.

```
aws events test-event-pattern \
    --event-pattern "{\"source\":[\"com.mycompany.myapp\"]}" \
    --event "{\"id\":\"1\",\"source\":\"com.mycompany.myapp\",\"detail-type\":\"myDetailType\",\"account\":\"123456789012\",\"region\":\"us-west-2\",\"time\":\"2017-04-11T20:11:04Z\"}"
```
Output:

```
{
    "Result": true
}
```
For more information, see [Amazon EventBridge event patterns](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-patterns.html) in the *Amazon EventBridge User Guide*.
+  For API details, see [TestEventPattern](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/events/test-event-pattern.html) in *AWS CLI Command Reference*.
