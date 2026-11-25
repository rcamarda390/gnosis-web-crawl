---
title: "Incident Manager examples using AWS CLI: delete-resource-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm-incidents_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Incident Manager examples using AWS CLI: delete-resource-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-incidents-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-incidents-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-incidents-code-examples-4.md
---

# Incident Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm-incidents_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Incident Manager examples using AWS CLI: delete-resource-policy.

## delete-resource-policy

<a name="ssm-incidents_DeleteResourcePolicy_cli_topic"></a>

The following code example shows how to use delete-resource-policy.

AWS CLI
To delete a resource policy
The following delete-resource-policy example deletes a resource policy from a response plan. This will revoke access from the principal or organization that the response plan was shared with.

```
aws ssm-incidents delete-resource-policy \
    --policy-id {{"be8b57191f0371f1c6827341aa3f0a03"}} \
    --resource-arn {{"arn:aws:ssm-incidents::123456789012:response-plan/Example-Response-Plan"}}
```
This command produces no output.
For more information, see [Working with shared contacts and response plans](https://docs.aws.amazon.com/incident-manager/latest/userguide/sharing.html) in the *Incident Manager User Guide*.
+  For API details, see [DeleteResourcePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-incidents/delete-resource-policy.html) in *AWS CLI Command Reference*.

## delete-response-plan

<a name="ssm-incidents_DeleteResponsePlan_cli_topic"></a>

The following code example shows how to use delete-response-plan.

AWS CLI
To delete a response plan
The following delete-response-plan example deletes the specified response plan.

```
aws ssm-incidents delete-response-plan \
    --arn {{"arn:aws:ssm-incidents::123456789012:response-plan/example-response"}}
```
This command produces no output.
For more information, see [Incident preparation](https://docs.aws.amazon.com/incident-manager/latest/userguide/incident-response.html) in the *Incident Manager User Guide*.
+  For API details, see [DeleteResponsePlan](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-incidents/delete-response-plan.html) in *AWS CLI Command Reference*.

## delete-timeline-event

<a name="ssm-incidents_DeleteTimelineEvent_cli_topic"></a>

The following code example shows how to use delete-timeline-event.

AWS CLI
To delete a timeline event
The following delete-timeline-event example deletes a custom timeline event from the specified incident record.

```
aws ssm-incidents delete-timeline-event \
    --event-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --incident-record-arn {{"arn:aws:ssm-incidents::123456789012:incident-record/Example-Response-Plan/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"}}
```
This command produces no output.
For more information, see [Incident details](https://docs.aws.amazon.com/incident-manager/latest/userguide/tracking-details.html) in the *Incident Manager User Guide*.
+  For API details, see [DeleteTimelineEvent](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-incidents/delete-timeline-event.html) in *AWS CLI Command Reference*.
