---
title: "Incident Manager examples using AWS CLI: list-replication-sets"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm-incidents_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Incident Manager examples using AWS CLI: list-replication-sets."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-incidents-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-incidents-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-incidents-code-examples-8.md
---

# Incident Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm-incidents_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Incident Manager examples using AWS CLI: list-replication-sets.

## list-replication-sets

<a name="ssm-incidents_ListReplicationSets_cli_topic"></a>

The following code example shows how to use list-replication-sets.

AWS CLI
To list the replication set
The following list-replication-sets example lists the replication set Incident Manager uses to replicate and encrypt data in your AWS account.

```
aws ssm-incidents list-replication-sets
```
Output:

```
{
    "replicationSetArns": [
        "arn:aws:ssm-incidents::123456789012:replication-set/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
    ]
}
```
For more information, see [Configuring replication sets and Findings in Incident Manager](https://docs.aws.amazon.com/incident-manager/latest/userguide/general-settings.html) in the *Incident Manager User Guide*.
+  For API details, see [ListReplicationSets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-incidents/list-replication-sets.html) in *AWS CLI Command Reference*.

## list-response-plans

<a name="ssm-incidents_ListResponsePlans_cli_topic"></a>

The following code example shows how to use list-response-plans.

AWS CLI
To list the available response plans
The following list-response-plans example lists the available response plans in your Amazon Web Services account.

```
aws ssm-incidents list-response-plans
```
Output:

```
{
    "responsePlanSummaries": [
        {
            "arn": "arn:aws:ssm-incidents::123456789012:response-plan/Example-Response-Plan",
            "displayName": "Example response plan",
            "name": "Example-Response-Plan"
        }
    ]
}
```
For more information, see [Incident preparation](https://docs.aws.amazon.com/incident-manager/latest/userguide/incident-response.html) in the *Incident Manager User Guide*.
+  For API details, see [ListResponsePlans](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-incidents/list-response-plans.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="ssm-incidents_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To list tags for a response plan
The following list-tags-for-resource example lists the tags associated with the specified response plan.

```
aws ssm-incidents list-tags-for-resource \
    --resource-arn {{"arn:aws:ssm-incidents::123456789012:response-plan/Example-Response-Plan"}}
```
Output:

```
{
    "tags": {
    "group1": "1"
    }
}
```
For more information, see [Tagging](https://docs.aws.amazon.com/incident-manager/latest/userguide/tagging.html) in the *Incident Manager User Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-incidents/list-tags-for-resource.html) in *AWS CLI Command Reference*.

## list-timeline-events

<a name="ssm-incidents_ListTimelineEvents_cli_topic"></a>

The following code example shows how to use list-timeline-events.

AWS CLI
To list timeline events of an incident
The following list-timeline-events example lists the timeline events of the specified incident.

```
aws ssm-incidents list-timeline-events \
    --incident-record-arn {{"arn:aws:ssm-incidents::123456789012:incident-record/Example-Response-Plan/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
Output:
