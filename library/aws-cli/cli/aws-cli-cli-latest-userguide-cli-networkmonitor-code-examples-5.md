---
title: "CloudWatch Network Monitoring examples using AWS CLI: tag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkmonitor_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch Network Monitoring examples using AWS CLI: tag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkmonitor-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkmonitor-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkmonitor-code-examples-6.md
---

# CloudWatch Network Monitoring examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkmonitor_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch Network Monitoring examples using AWS CLI: tag-resource.

## tag-resource

<a name="networkmonitor_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To tag a resource
The following tag-resource example tags a monitor named Example_NetworkMonitor with Environment=Dev and Application=PetStore tags.

```
aws networkmonitor tag-resource \
    --resource-arn {{arn:aws:networkmonitor:region:123456789012:monitor/Example_NetworkMonitor}} \
    --tags {{Environment=Dev,Application=PetStore}}
```
This command produces no output.
For more information, see [How Amazon CloudWatch Network Monitor Works](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/nw-monitor-how-it-works.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkmonitor/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="networkmonitor_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To untag a resource
The following untag-resource example removes a tag-keys parameter with the key-value pair of Environment Application from its association with a monitor named Example_NetworkMonitor.

```
aws networkmonitor untag-resource \
    --resource-arn {{arn:aws:networkmonitor:region:123456789012:monitor/Example_NetworkMonitor}} \
    --tag-keys {{Environment}} {{Application}}
```
This command produces no output.
For more information, see [How Amazon CloudWatch Network Monitor Works](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/nw-monitor-how-it-works.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkmonitor/untag-resource.html) in *AWS CLI Command Reference*.

## update-monitor

<a name="networkmonitor_UpdateMonitor_cli_topic"></a>

The following code example shows how to use update-monitor.

AWS CLI
To update a monitor
The following update-monitor example changes a monitor's aggregationPeriod from 60 seconds to 30 seconds.

```
aws networkmonitor update-monitor \
    --monitor-name {{Example_NetworkMonitor}} \
    --aggregation-period {{30}}
```
Output:

```
{
    "monitorArn": "arn:aws:networkmonitor:region:123456789012:monitor/Example_NetworkMonitor",
    "monitorName": "Example_NetworkMonitor",
    "state": "PENDING",
    "aggregationPeriod": 30,
    "tags": {
        "Monitor": "Monitor1"
    }
}
```
For more information, see [How Amazon CloudWatch Network Monitor Works](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/nw-monitor-how-it-works.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [UpdateMonitor](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkmonitor/update-monitor.html) in *AWS CLI Command Reference*.
