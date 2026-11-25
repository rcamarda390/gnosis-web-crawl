---
title: "CloudWatch Logs examples using AWS CLI: get-log-events"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudwatch-logs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch Logs examples using AWS CLI: get-log-events."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-logs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-logs-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-logs-code-examples-4.md
---

# CloudWatch Logs examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudwatch-logs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch Logs examples using AWS CLI: get-log-events.

## get-log-events

<a name="cloudwatch-logs_GetLogEvents_cli_topic"></a>

The following code example shows how to use get-log-events.

AWS CLI
To get log events from a log stream
The following get-log-events example retrieves log events from a log stream named 20150601 in the log group my-logs.

```
aws logs get-log-events \
    --log-group-name {{my-logs}} \
    --log-stream-name {{20150601}}
```
Output:

```
{
    "nextForwardToken": "f/31961209122447488583055879464742346735121166569214640130",
    "events": [
        {
            "ingestionTime": 1433190494190,
            "timestamp": 1433190184356,
            "message": "Example Event 1"
        },
        {
            "ingestionTime": 1433190516679,
            "timestamp": 1433190184356,
            "message": "Example Event 1"
        },
        {
            "ingestionTime": 1433190494190,
            "timestamp": 1433190184358,
            "message": "Example Event 2"
        }
    ],
    "nextBackwardToken": "b/31961209122358285602261756944988674324553373268216709120"
}
```
For more information, see [Working with log groups and log streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Working-with-log-groups-and-streams.html#ViewingLogData) in the *Amazon CloudWatch Logs User Guide*.
+  For API details, see [GetLogEvents](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/logs/get-log-events.html) in *AWS CLI Command Reference*.

## put-log-events

<a name="cloudwatch-logs_PutLogEvents_cli_topic"></a>

The following code example shows how to use put-log-events.

AWS CLI
To put log events into a log stream
The following put-log-events example puts log events to a log stream named 20150601 in the log group my-logs. The command reads a JSON array of events from a file named events in the current directory.

```
aws logs put-log-events \
    --log-group-name {{my-logs}} \
    --log-stream-name {{20150601}} \
    --log-events {{file://events}}
```
Contents of events:

```
[
    {
        "timestamp": 1433190184356,
        "message": "Example Event 1"
    },
    {
        "timestamp": 1433190184358,
        "message": "Example Event 2"
    },
    {
        "timestamp": 1433190184360,
        "message": "Example Event 3"
    }
]
```
Output:

```
{
    "nextSequenceToken": "49542672486831074009579604567656788214806863282469607346"
}
```
Each subsequent call requires the next sequence token provided by the previous call to be specified with the sequence token option.

```
aws logs put-log-events \
    --log-group-name {{my-logs}} \
    --log-stream-name {{20150601}} \
    --log-events {{file://events2}} \
    --sequence-token {{"49542672486831074009579604567656788214806863282469607346"}}
```
Contents of events2:

```
[
    {
        "timestamp": 1433190184362,
        "message": "Example Event 4"
    },
    {
        "timestamp": 1433190184364,
        "message": "Example Event 5"
    }
]
```
Output:

```
{
    "nextSequenceToken": "49542672486831074009579604567900991230369019956308219826"
}
```
For more information, see [Working with log groups and log streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Working-with-log-groups-and-streams.html) in the *Amazon CloudWatch Logs User Guide*.
+  For API details, see [PutLogEvents](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/logs/put-log-events.html) in *AWS CLI Command Reference*.
