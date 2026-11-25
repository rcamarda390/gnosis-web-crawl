---
title: "Incident Manager examples using AWS CLI: update-deletion-protection"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm-incidents_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Incident Manager examples using AWS CLI: update-deletion-protection."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-incidents-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-incidents-code-examples-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-incidents-code-examples-11.md
---

# Incident Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm-incidents_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Incident Manager examples using AWS CLI: update-deletion-protection.

## update-deletion-protection

<a name="ssm-incidents_UpdateDeletionProtection_cli_topic"></a>

The following code example shows how to use update-deletion-protection.

AWS CLI
To update replication set deletion protection
The following update-deletion-protection example updates the deletion protection in your account to protect you from deleting the last Region in your replication set.

```
aws ssm-incidents update-deletion-protection \
    --arn {{"arn:aws:ssm-incidents::123456789012:replication-set/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --deletion-protected
```
This command produces no output.
For more information, see [Configuring replication sets and Findings in Incident Manager](https://docs.aws.amazon.com/incident-manager/latest/userguide/general-settings.html) in the *Incident Manager User Guide*.
+  For API details, see [UpdateDeletionProtection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-incidents/update-deletion-protection.html) in *AWS CLI Command Reference*.

## update-incident-record

<a name="ssm-incidents_UpdateIncidentRecord_cli_topic"></a>

The following code example shows how to use update-incident-record.

AWS CLI
To update an incident record
The following update-incident-record example resolves the specified incident.

```
aws ssm-incidents update-incident-record \
    --arn {{"arn:aws:ssm-incidents::123456789012:incident-record/Example-Response-Plan/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --status {{"RESOLVED"}}
```
This command produces no output.
For more information, see [Incident details](https://docs.aws.amazon.com/incident-manager/latest/userguide/tracking-details.html) in the *Incident Manager User Guide*.
+  For API details, see [UpdateIncidentRecord](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-incidents/update-incident-record.html) in *AWS CLI Command Reference*.

## update-related-items

<a name="ssm-incidents_UpdateRelatedItems_cli_topic"></a>

The following code example shows how to use update-related-items.

AWS CLI
To update an incidents related item
The following update-related-items example removes a related item from the specified incident record.

```
aws ssm-incidents update-related-items \
    --incident-record-arn {{"arn:aws:ssm-incidents::123456789012:incident-record/Example-Response-Plan/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --related-items-update '{{{"itemToRemove": {"type": "OTHER", "value": {"url": "https://console.aws.amazon.com/systems-manager/opsitems/oi-8ef82158e190/workbench?region=us-west-2"}}}}}'
```
This command produces no output.
For more information, see [Incident details](https://docs.aws.amazon.com/incident-manager/latest/userguide/tracking-details.html) in the *Incident Manager User Guide*.
+  For API details, see [UpdateRelatedItems](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-incidents/update-related-items.html) in *AWS CLI Command Reference*.

## update-replication-set

<a name="ssm-incidents_UpdateReplicationSet_cli_topic"></a>

The following code example shows how to use update-replication-set.

AWS CLI
To update a replication set
The following update-replication-set example deletes the us-west-2 Region from the replication set.

```
aws ssm-incidents update-replication-set \
    --arn {{"arn:aws:ssm-incidents::123456789012:replication-set/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --actions '{{[{"deleteRegionAction": {"regionName": "us-west-2"}}]}}'
```
This command produces no output.
For more information, see [Configuring replication sets and Findings in Incident Manager](https://docs.aws.amazon.com/incident-manager/latest/userguide/general-settings.html) in the *Incident Manager User Guide*.
+  For API details, see [UpdateReplicationSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-incidents/update-replication-set.html) in *AWS CLI Command Reference*.
