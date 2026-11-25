---
title: "CloudWatch Network Monitoring examples using AWS CLI: delete-probe"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkmonitor_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch Network Monitoring examples using AWS CLI: delete-probe."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkmonitor-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkmonitor-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkmonitor-code-examples-4.md
---

# CloudWatch Network Monitoring examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkmonitor_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch Network Monitoring examples using AWS CLI: delete-probe.

## delete-probe

<a name="networkmonitor_DeleteProbe_cli_topic"></a>

The following code example shows how to use delete-probe.

AWS CLI
To delete a probe
The following delete-probe example deletes a probe with the ID probe-12345 from a network monitor named Example_NetworkMonitor.

```
aws networkmonitor delete-probe \
    --monitor-name {{Example_NetworkMonitor}} \
    --probe-id {{probe-12345}}
```
This command produces no output.
For more information, see [How Amazon CloudWatch Network Monitor Works](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/nw-monitor-how-it-works.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [DeleteProbe](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkmonitor/delete-probe.html) in *AWS CLI Command Reference*.

## get-monitor

<a name="networkmonitor_GetMonitor_cli_topic"></a>

The following code example shows how to use get-monitor.

AWS CLI
To get monitor information
The following get-monitor example gets information about a monitor named Example_NetworkMonitor.

```
aws networkmonitor get-monitor \
    --monitor-name {{Example_NetworkMonitor}}
```
Output:

```
{
    "monitorArn": "arn:aws:networkmonitor:region:123456789012:monitor/Example_NetworkMonitor",
    "monitorName": "Example_NetworkMonitor",
    "state": "ACTIVE",
    "aggregationPeriod": 60,
    "tags": {},
    "probes": [],
    "createdAt": "2024-04-01T17:58:07.211000-04:00",
    "modifiedAt": "2024-04-01T17:58:07.211000-04:00"
}
```
For more information, see [How Amazon CloudWatch Network Monitor Works](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/nw-monitor-how-it-works.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [GetMonitor](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkmonitor/get-monitor.html) in *AWS CLI Command Reference*.

## get-probe

<a name="networkmonitor_GetProbe_cli_topic"></a>

The following code example shows how to use get-probe.

AWS CLI
To view probe details
The following get-probe example returns details about a probe with the probeID probe-12345 that's associated with a monitor named Example_NetworkMonitor.

```
aws networkmonitor get-probe \
    --monitor-name {{Example_NetworkMonitor}} \
    --probe-id {{probe-12345}}
```
Output:

```
{
    "probeId": "probe-12345",
    "probeArn": "arn:aws:networkmonitor:region:123456789012:probe/probe-12345",
    "sourceArn": "arn:aws:ec2:region:123456789012:subnet/subnet-12345",
    "destination": "10.0.0.100",
    "destinationPort": 80,
    "protocol": "TCP",
    "packetSize": 56,
    "addressFamily": "IPV4",
    "vpcId": "vpc-12345",
    "state": "ACTIVE",
    "createdAt": "2024-03-29T12:41:57.314000-04:00",
    "modifiedAt": "2024-03-29T12:42:28.610000-04:00",
    "tags": {
        "Name": "Probe1"
    }
}
```
For more information, see [How Amazon CloudWatch Network Monitor Works](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/nw-monitor-how-it-works.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [GetProbe](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkmonitor/get-probe.html) in *AWS CLI Command Reference*.
