---
title: "CloudWatch Network Monitoring examples using AWS CLI: update-probe"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkmonitor_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch Network Monitoring examples using AWS CLI: update-probe."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkmonitor-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkmonitor-code-examples-5.md
---

# CloudWatch Network Monitoring examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkmonitor_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch Network Monitoring examples using AWS CLI: update-probe.

## update-probe

<a name="networkmonitor_UpdateProbe_cli_topic"></a>

The following code example shows how to use update-probe.

AWS CLI
To update a probe
The following update-probe example updates a probe's original destination IP address and also updates the packetSize to 60.

```
aws networkmonitor update-probe \
    --monitor-name {{Example_NetworkMonitor}} \
    --probe-id {{probe-12345}} \
    --destination {{10.0.0.150}} \
    --packet-size {{60}}
```
Output:

```
{
    "probeId": "probe-12345",
    "probeArn": "arn:aws:networkmonitor:region:123456789012:probe/probe-12345",
    "sourceArn": "arn:aws:ec2:region:123456789012:subnet/subnet-12345",
    "destination": "10.0.0.150",
    "destinationPort": 80,
    "protocol": "TCP",
    "packetSize": 60,
    "addressFamily": "IPV4",
    "vpcId": "vpc-12345",
    "state": "PENDING",
    "createdAt": "2024-03-29T12:41:57.314000-04:00",
    "modifiedAt": "2024-03-29T13:52:23.115000-04:00",
    "tags": {
        "Name": "Probe1"
    }
}
```
For more information, see [How Amazon CloudWatch Network Monitor Works](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/nw-monitor-how-it-works.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [UpdateProbe](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkmonitor/update-probe.html) in *AWS CLI Command Reference*.
