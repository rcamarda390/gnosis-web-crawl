---
title: "Network Flow Monitor examples using AWS CLI: update-monitor"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkflowmonitor_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Network Flow Monitor examples using AWS CLI: update-monitor."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkflowmonitor-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkflowmonitor-code-examples-7.md
---

# Network Flow Monitor examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkflowmonitor_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Network Flow Monitor examples using AWS CLI: update-monitor.

## update-monitor

<a name="networkflowmonitor_UpdateMonitor_cli_topic"></a>

The following code example shows how to use update-monitor.

AWS CLI
To update an existing monitor
The following update-monitor example updates the monitor named Demo in the specified account.

```
aws networkflowmonitor update-monitor \
    --monitor-name {{Demo}} \
    --local-resources-to-add type="AWS::EC2::VPC",identifier="arn:aws:ec2:us-west-2:123456789012:vpc/vpc-048d08dfbec623f94"
```
Output:

```
{
    "monitorArn": "arn:aws:networkflowmonitor:us-west-2:123456789012:monitor/Demo",
    "monitorName": "Demo",
    "monitorStatus": "ACTIVE",
    "tags": {
        "Value": "Production",
        "Key": "stack"
    }
}
```
For more information, see [Components and features of Network Flow Monitor](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-NetworkFlowMonitor-components.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [UpdateMonitor](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkflowmonitor/update-monitor.html) in *AWS CLI Command Reference*.
