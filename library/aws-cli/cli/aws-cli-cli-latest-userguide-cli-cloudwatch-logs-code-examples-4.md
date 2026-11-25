---
title: "CloudWatch Logs examples using AWS CLI: put-retention-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudwatch-logs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch Logs examples using AWS CLI: put-retention-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-logs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-logs-code-examples-3.md
---

# CloudWatch Logs examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudwatch-logs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch Logs examples using AWS CLI: put-retention-policy.

## put-retention-policy

<a name="cloudwatch-logs_PutRetentionPolicy_cli_topic"></a>

The following code example shows how to use put-retention-policy.

AWS CLI
To set the retention policy of a log group
The following put-retention-policy example adds a 5 day retention policy to a log group named my-logs.

```
aws logs put-retention-policy \
    --log-group-name {{my-logs}} \
    --retention-in-days {{5}}
```
This command produces no output.
For more information, see [Working with log groups and log streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Working-with-log-groups-and-streams.html) in the *Amazon CloudWatch Logs User Guide*.
+  For API details, see [PutRetentionPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/logs/put-retention-policy.html) in *AWS CLI Command Reference*.

## start-live-tail

<a name="cloudwatch-logs_StartLiveTail_cli_topic"></a>

The following code example shows how to use start-live-tail.

AWS CLI
To start a Live Tail session on a log group
The following start-live-tail example starts a Live Tail session on a log group named my-logs.

```
aws logs start-live-tail \
    --log-group-identifiers {{arn:aws:logs:us-west-2:123456789012:log-group:my-logs}}
```
Output:

```
INFO Processing request a1b2c3d4-5678-90ab-cdef-EXAMPLE11111
INFO Request a1b2c3d4-5678-90ab-cdef-EXAMPLE11111 completed in 120 ms
```
The following command starts a Live Tail session on a log group named my-logs in interactive mode.

```
aws logs start-live-tail \
    --log-group-identifiers {{arn:aws:logs:us-west-2:123456789012:log-group:my-logs}} \
    --mode {{interactive}}
```
This command produces no output. It displays an interactive Live Tail session in the terminal.
In interactive mode you can highlight as many as five terms in the tailed logs. The severity codes are highlighted by default. Press h to enter the highlight mode and then type in the terms to be highlighted, one at a time, and press enter. Press c to clear the highlighted term(s). Press t to toggle formatting between JSON/Plain text. Press Esc to exit the Live Tail session. Press up / down keys to scroll up or down between log events, use Ctrl + u / Ctrl + d to scroll faster. Press q to scroll to latest log events.
For more information, see [Troubleshoot with CloudWatch Logs Live Tail](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatchLogs_LiveTail.html) in the *Amazon CloudWatch Logs User Guide*.
+  For API details, see [StartLiveTail](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/logs/start-live-tail.html) in *AWS CLI Command Reference*.
