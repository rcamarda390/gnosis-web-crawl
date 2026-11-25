---
title: "GuardDuty examples using AWS CLI: create-publishing-destination"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_guardduty_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use GuardDuty examples using AWS CLI: create-publishing-destination."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-guardduty-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-guardduty-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-guardduty-code-examples-4.md
---

# GuardDuty examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_guardduty_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GuardDuty examples using AWS CLI: create-publishing-destination.

## create-publishing-destination

<a name="guardduty_CreatePublishingDestination_cli_topic"></a>

The following code example shows how to use create-publishing-destination.

AWS CLI
To create a publishing destination to export GuardDuty findings in the current region to.
The following create-publishing-destination example shows how to set up a publishing destination to export current (not archived) GuardDuty findings to keep track of historical findings data.

```
aws guardduty create-publishing-destination \
    --detector-id {{b6b992d6d2f48e64bc59180bfexample}} \
    --destination-type {{S3}} \
    --destination-properties '{{DestinationArn=arn:aws:s3:::amzn-s3-demo-bucket,KmsKeyArn=arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}'
```
Output:

```
{
    "DestinationId": "46b99823849e1bbc242dfbe3cexample"
}
```
For more information, see [Exporting generated GuardDuty findings to Amazon S3 buckets](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_exportfindings.html) in the *GuardDuty User Guide*.
+  For API details, see [CreatePublishingDestination](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/guardduty/create-publishing-destination.html) in *AWS CLI Command Reference*.

## create-sample-findings

<a name="guardduty_CreateSampleFindings_cli_topic"></a>

The following code example shows how to use create-sample-findings.

AWS CLI
To create sample GuardDuty findings in the current region.
The following create-sample-findings example creates a sample finding of the provided types.

```
aws guardduty create-sample-findings \
    --detector-id {{b6b992d6d2f48e64bc59180bfexample}} \
    --finding-types {{UnauthorizedAccess:EC2/TorClient}} {{UnauthorizedAccess:EC2/TorRelay}}
```
This command produces no output.
For more information, see [Sample findings](https://docs.aws.amazon.com/guardduty/latest/ug/sample_findings.html) in the *GuardDuty User Guide*.
+  For API details, see [CreateSampleFindings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/guardduty/create-sample-findings.html) in *AWS CLI Command Reference*.

## create-threat-intel-set

<a name="guardduty_CreateThreatIntelSet_cli_topic"></a>

The following code example shows how to use create-threat-intel-set.

AWS CLI
To create and activate a new threat intel set
The following create-threat-intel-set example creates and activates a threat intel set in the current Region.

```
aws guardduty create-threat-intel-set \
    --detector-id {{b6b992d6d2f48e64bc59180bfexample}} \
    --name {{myThreatSet-example}} \
    --format {{TXT}} \
    --location {{s3://amzn-s3-demo-bucket/threatlist.csv}} \
    --activate
```
Output:

```
{
    "ThreatIntelSetId": "20b9a4691aeb33506b808878cexample"
}
```
For more information, see [Working with Trusted IP Lists and Threat Lists](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_upload_lists.html) in the *GuardDuty User Guide*.
+  For API details, see [CreateThreatIntelSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/guardduty/create-threat-intel-set.html) in *AWS CLI Command Reference*.

## decline-invitations

<a name="guardduty_DeclineInvitations_cli_topic"></a>

The following code example shows how to use decline-invitations.

AWS CLI
To decline an invitation to have Guardduty managed by another account in the current region.
The following decline-invitations example declines a membership invitation.

```
aws guardduty decline-invitations \
    --account-ids {{123456789012}}
```
Output:

```
{
    "UnprocessedAccounts": []
}
```
For more information, see [Managing GuardDuty accounts by invitation](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_invitations.html) in the *Amazon GuardDuty User Guide*.
+  For API details, see [DeclineInvitations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/guardduty/decline-invitations.html) in *AWS CLI Command Reference*.
