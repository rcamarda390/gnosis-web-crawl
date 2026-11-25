---
title: "Amazon EC2 examples using AWS CLI: delete-traffic-mirror-filter-rule"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: delete-traffic-mirror-filter-rule."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-89.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-91.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: delete-traffic-mirror-filter-rule.

## delete-traffic-mirror-filter-rule

<a name="ec2_DeleteTrafficMirrorFilterRule_cli_topic"></a>

The following code example shows how to use delete-traffic-mirror-filter-rule.

AWS CLI
To delete a traffic mirror filter rule
The following delete-traffic-mirror-filter-rule example deletes the specified traffic mirror filter rule.

```
aws ec2 delete-traffic-mirror-filter-rule \
    --traffic-mirror-filter-rule-id {{tmfr-081f71283bEXAMPLE}}
```
Output:

```
{
    "TrafficMirrorFilterRuleId": "tmfr-081f71283bEXAMPLE"
}
```
For more information, see [Create, modify, or delete a traffic mirror filter](https://docs.aws.amazon.com/vpc/latest/mirroring/create-traffic-mirroring-filter.html) in the *AWS Traffic Mirroring Guide*.
+  For API details, see [DeleteTrafficMirrorFilterRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-traffic-mirror-filter-rule.html) in *AWS CLI Command Reference*.

## delete-traffic-mirror-filter

<a name="ec2_DeleteTrafficMirrorFilter_cli_topic"></a>

The following code example shows how to use delete-traffic-mirror-filter.

AWS CLI
To delete a traffic mirror filter
The following delete-traffic-mirror-filter example deletes the specified traffic mirror filter.

```
aws ec2 delete-traffic-mirror-filter \
    --traffic-mirror-filter-id {{tmf-0be0b25fcdEXAMPLE}}
```
Output:

```
{
    "TrafficMirrorFilterId": "tmf-0be0b25fcdEXAMPLE"
}
```
For more information, see [Create, modify, or delete a traffic mirror filter](https://docs.aws.amazon.com/vpc/latest/mirroring/create-traffic-mirroring-filter.html) in the *AWS Traffic Mirroring Guide*.
+  For API details, see [DeleteTrafficMirrorFilter](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-traffic-mirror-filter.html) in *AWS CLI Command Reference*.

## delete-traffic-mirror-session

<a name="ec2_DeleteTrafficMirrorSession_cli_topic"></a>

The following code example shows how to use delete-traffic-mirror-session.

AWS CLI
To delete a traffic mirror session
The following delete-traffic-mirror-session example deletes the specified traffic mirror-session.

```
aws ec2 delete-traffic-mirror-session \
    --traffic-mirror-session-id {{tms-0af3141ce5EXAMPLE}}
```
Output:

```
{
    "TrafficMirrorSessionId": "tms-0af3141ce5EXAMPLE"
}
```
For more information, see [Create, modify, or delete a traffic mirror session](https://docs.aws.amazon.com/vpc/latest/mirroring/create-traffic-mirroring-session.html) in the *AWS Traffic Mirroring Guide*.
+  For API details, see [DeleteTrafficMirrorSession](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-traffic-mirror-session.html) in *AWS CLI Command Reference*.

## delete-traffic-mirror-target

<a name="ec2_DeleteTrafficMirrorTarget_cli_topic"></a>

The following code example shows how to use delete-traffic-mirror-target.

AWS CLI
To delete a traffic mirror target
The following delete-traffic-mirror-target example deletes the specified traffic mirror target.

```
aws ec2 delete-traffic-mirror-target \
    --traffic-mirror-target-id {{tmt-060f48ce9EXAMPLE}}
```
Output:

```
{
    "TrafficMirrorTargetId": "tmt-060f48ce9EXAMPLE"
}
```
For more information, see [Create or delete a traffic mirror target](https://docs.aws.amazon.com/vpc/latest/mirroring/create-traffic-mirroring-target.html) in the *AWS Traffic Mirroring Guide*.
+  For API details, see [DeleteTrafficMirrorTarget](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-traffic-mirror-target.html) in *AWS CLI Command Reference*.
