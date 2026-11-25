---
title: "Incident Manager examples using AWS CLI: create-timeline-event"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm-incidents_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Incident Manager examples using AWS CLI: create-timeline-event."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-incidents-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-incidents-code-examples-3.md
---

# Incident Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm-incidents_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Incident Manager examples using AWS CLI: create-timeline-event.

## create-timeline-event

<a name="ssm-incidents_CreateTimelineEvent_cli_topic"></a>

The following code example shows how to use create-timeline-event.

AWS CLI
Example 1: To create a custom timeline event
The following create-timeline-event example creates a custom timeline event at the specified time on the specified incident.

```
aws ssm-incidents create-timeline-event \
    --event-data "\"example timeline event\"" \
    --event-time {{2022-10-01T20:30:00.000}} \
    --event-type {{"Custom Event"}} \
    --incident-record-arn {{"arn:aws:ssm-incidents::123456789012:incident-record/Example-Response-Plan/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
Output:

```
{
    "eventId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "incidentRecordArn": "arn:aws:ssm-incidents::123456789012:incident-record/Example-Response-Plan/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
Example 2: To create a timeline event with an incident note
The following create-timeline-event example creates a timeline event that is listed in the 'Incident notes' panel.

```
aws ssm-incidents create-timeline-event \
    --event-data "\"New {{Note}}\"" \
    --event-type "Note" \
    --incident-record-arn {{"arn:aws:ssm-incidents::123456789012:incident-record/Test/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"}} \
    --event-time {{2023-06-20T12:06:00.000}} \
    --event-references '{{[{"resource":"arn:aws:ssm-incidents::123456789012:incident-record/Test/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"}]}}'
```
Output:

## create-timeline-event (cont. 1)

```
{
    "eventId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
    "incidentRecordArn": "arn:aws:ssm-incidents::123456789012:incident-record/Example-Response-Plan/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Incident details](https://docs.aws.amazon.com/incident-manager/latest/userguide/tracking-details.html) in the *Incident Manager User Guide*.
+  For API details, see [CreateTimelineEvent](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-incidents/create-timeline-event.html) in *AWS CLI Command Reference*.

## delete-incident-record

<a name="ssm-incidents_DeleteIncidentRecord_cli_topic"></a>

The following code example shows how to use delete-incident-record.

AWS CLI
To delete an incident record
The following delete-incident-record example deletes the specified incident record.

```
aws ssm-incidents delete-incident-record \
    --arn {{"arn:aws:ssm-incidents::123456789012:incident-record/Example-Response-Plan/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Incident tracking](https://docs.aws.amazon.com/incident-manager/latest/userguide/tracking.html) in the *Incident Manager User Guide*.
+  For API details, see [DeleteIncidentRecord](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-incidents/delete-incident-record.html) in *AWS CLI Command Reference*.

## delete-replication-set

<a name="ssm-incidents_DeleteReplicationSet_cli_topic"></a>

The following code example shows how to use delete-replication-set.

AWS CLI
To delete the replication set
The following delete-replication-set example deletes the replication set from your Amazon Web Services account. Deleting the replication set also deletes all Incident Manager data. This can't be undone.

```
aws ssm-incidents delete-replication-set \
    --arn {{"arn:aws:ssm-incidents::123456789012:replication-set/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Configuring replication sets and Findings in Incident Manager](https://docs.aws.amazon.com/incident-manager/latest/userguide/general-settings.html) in the *Incident Manager User Guide*.
+  For API details, see [DeleteReplicationSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-incidents/delete-replication-set.html) in *AWS CLI Command Reference*.
