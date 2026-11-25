---
title: "Amazon EC2 examples using AWS CLI: create-traffic-mirror-filter-rule"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: create-traffic-mirror-filter-rule."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-55.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-57.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: create-traffic-mirror-filter-rule.

## create-traffic-mirror-filter-rule

<a name="ec2_CreateTrafficMirrorFilterRule_cli_topic"></a>

The following code example shows how to use create-traffic-mirror-filter-rule.

AWS CLI
To create a filter rule for incoming TCP traffic
The following create-traffic-mirror-filter-rule example creates a rule that you can use to mirror all incoming TCP traffic. Before you run this command, use create-traffic-mirror-filter to create the traffic mirror filter.

```
aws ec2 create-traffic-mirror-filter-rule \
    --description '{{TCP Rule}}' \
    --destination-cidr-block {{0.0.0.0/0}}  \
    --protocol {{6}} \
    --rule-action {{accept}} \
    --rule-number {{1}} \
    --source-cidr-block {{0.0.0.0/0}} \
    --traffic-direction {{ingress}} \
    --traffic-mirror-filter-id {{tmf-04812ff784b25ae67}}
```
Output:

```
{
    "TrafficMirrorFilterRule": {
        "DestinationCidrBlock": "0.0.0.0/0",
        "TrafficMirrorFilterId": "tmf-04812ff784b25ae67",
        "TrafficMirrorFilterRuleId": "tmfr-02d20d996673f3732",
        "SourceCidrBlock": "0.0.0.0/0",
        "TrafficDirection": "ingress",
        "Description": "TCP Rule",
        "RuleNumber": 1,
        "RuleAction": "accept",
        "Protocol": 6
    },
    "ClientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Create a traffic mirror filter](https://docs.aws.amazon.com/vpc/latest/mirroring/create-traffic-mirroring-filter.html) in the *Traffic Mirroring Guide*.
+  For API details, see [CreateTrafficMirrorFilterRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-traffic-mirror-filter-rule.html) in *AWS CLI Command Reference*.

## create-traffic-mirror-filter

<a name="ec2_CreateTrafficMirrorFilter_cli_topic"></a>

The following code example shows how to use create-traffic-mirror-filter.

AWS CLI
To create a traffic mirror filter
The following create-traffic-mirror-filter example creates a traffic mirror filter. After you create the filter, use create-traffic-mirror-filter-rule to add rules.

```
aws ec2 create-traffic-mirror-filter \
    --description '{{TCP Filter}}'
```
Output:

```
{
    "ClientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "TrafficMirrorFilter": {
        "TrafficMirrorFilterId": "tmf-04812ff784EXAMPLE",
        "Description": "TCP Filter",
        "EgressFilterRules": [],
        "IngressFilterRules": [],
        "Tags": [],
        "NetworkServices": []
    }
}
```
For more information, see [Create a traffic mirror filter](https://docs.aws.amazon.com/vpc/latest/mirroring/create-traffic-mirroring-filter.html) in the *Traffic Mirroring Guide*.
+  For API details, see [CreateTrafficMirrorFilter](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-traffic-mirror-filter.html) in *AWS CLI Command Reference*.
