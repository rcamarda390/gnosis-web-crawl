---
title: "Incident Manager examples using AWS CLI: update-response-plan"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm-incidents_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Incident Manager examples using AWS CLI: update-response-plan."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-incidents-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-incidents-code-examples-10.md
---

# Incident Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm-incidents_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Incident Manager examples using AWS CLI: update-response-plan.

## update-response-plan

<a name="ssm-incidents_UpdateResponsePlan_cli_topic"></a>

The following code example shows how to use update-response-plan.

AWS CLI
To update a response plan
The following update-response-plan example removes a chat channel from the specified response plan.

```
aws ssm-incidents update-response-plan \
    --arn {{"arn:aws:ssm-incidents::123456789012:response-plan/Example-Response-Plan"}} \
    --chat-channel '{{{"empty":{}}}}'
```
This command produces no output.
For more information, see [Incident preparation](https://docs.aws.amazon.com/incident-manager/latest/userguide/incident-response.html) in the *Incident Manager User Guide*.
+  For API details, see [UpdateResponsePlan](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-incidents/update-response-plan.html) in *AWS CLI Command Reference*.

## update-timeline-event

<a name="ssm-incidents_UpdateTimelineEvent_cli_topic"></a>

The following code example shows how to use update-timeline-event.

AWS CLI
To update a timeline event
The following update-timeline-event example updates the time that the event occurred.

```
aws ssm-incidents update-timeline-event \
    --event-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --incident-record-arn {{"arn:aws:ssm-incidents::123456789012:incident-record/Example-Response-Plan/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"}} \
    --event-time {{"2021-05-21T18:10:57+00:00"}}
```
This command produces no output.
For more information, see [Incident details](https://docs.aws.amazon.com/incident-manager/latest/userguide/tracking-details.html) in the *Incident Manager User Guide*.
+  For API details, see [UpdateTimelineEvent](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-incidents/update-timeline-event.html) in *AWS CLI Command Reference*.
