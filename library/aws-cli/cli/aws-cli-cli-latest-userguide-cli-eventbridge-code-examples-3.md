---
title: "EventBridge examples using AWS CLI: put-events"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_eventbridge_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use EventBridge examples using AWS CLI: put-events."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eventbridge-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eventbridge-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eventbridge-code-examples-4.md
---

# EventBridge examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_eventbridge_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use EventBridge examples using AWS CLI: put-events.

## put-events

<a name="eventbridge_PutEvents_cli_topic"></a>

The following code example shows how to use put-events.

AWS CLI
To send a custom event to CloudWatch Events
The following put-events example sends a custom event to CloudWatch Events. The event is contained within the putevents.json file.

```
aws events put-events \
    --entries {{file://putevents.json}}
```
Contents of putevents.json:

```
[
    {
        "Source": "com.mycompany.myapp",
        "Detail": "{ \"key1\": \"value1\", \"key2\": \"value2\" }",
        "Resources": [
            "resource1",
            "resource2"
        ],
        "DetailType": "myDetailType"
    },
    {
        "Source": "com.mycompany.myapp",
        "Detail": "{ \"key1\": \"value3\", \"key2\": \"value4\" }",
        "Resources": [
            "resource1",
            "resource2"
        ],
        "DetailType": "myDetailType"
    }
]
```
Output:

```
{
    "FailedEntryCount": 0,
    "Entries": [
        {
            "EventId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
        },
        {
            "EventId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
        }
    ]
}
```
For more information, see [Sending events with PutEvents in Amazon EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-putevents.html) in the *Amazon EventBridge User Guide*.
+  For API details, see [PutEvents](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/events/put-events.html) in *AWS CLI Command Reference*.

## put-rule

<a name="eventbridge_PutRule_cli_topic"></a>

The following code example shows how to use put-rule.

AWS CLI
To create CloudWatch Events rules
The following put-rule example creates a rule that triggers every day at 9:00am (UTC). If you use put-targets to add a Lambda function as a target of this rule, you could run the Lambda function every day at the specified time.

```
aws events put-rule \
    --name {{"DailyLambdaFunction"}} \
    --schedule-expression {{"cron(0 9 * * ? *)"}}
```
Output:

```
{
    "RuleArn": "arn:aws:events:us-west-2:123456789012:rule/DailyLambdaFunction"
}
```
The following put-rule example creates a rule that triggers when any EC2 instance in the region changes state.

```
aws events put-rule \
    --name {{"EC2InstanceStateChanges"}} \
    --event-pattern "{\"source\":[\"aws.ec2\"],\"detail-type\":[\"EC2 Instance State-change Notification\"]}" \
    --role-arn {{"arn:aws:iam::123456789012:role/MyRoleForThisRule"}}
```
Output:

```
{
    "RuleArn": "arn:aws:events:us-west-2:123456789012:rule/EC2InstanceStateChanges"
}
```
The following put-rule example creates a rule that triggers when any EC2 instance in the region is stopped or terminated.

```
aws events put-rule \
    --name {{"EC2InstanceStateChangeStopOrTerminate"}} \
    --event-pattern "{\"source\":[\"aws.ec2\"],\"detail-type\":[\"EC2 Instance State-change Notification\"],\"detail\":{\"state\":[\"stopped\",\"terminated\"]}}" \
    --role-arn {{"arn:aws:iam::123456789012:role/MyRoleForThisRule"}}
```
Output:

```
{
    "RuleArn": "arn:aws:events:us-west-2:123456789012:rule/EC2InstanceStateChangeStopOrTerminate"
}
```
For more information, see [Rules in Amazon EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rules.html) in the *Amazon EventBridge User Guide*.
+  For API details, see [PutRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/events/put-rule.html) in *AWS CLI Command Reference*.
