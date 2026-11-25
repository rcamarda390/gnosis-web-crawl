---
title: "GuardDuty examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_guardduty_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use GuardDuty examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-guardduty-code-examples-2.md
---

# GuardDuty examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_guardduty_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GuardDuty examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with GuardDuty.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## accept-invitation

<a name="guardduty_AcceptInvitation_cli_topic"></a>

The following code example shows how to use accept-invitation.

AWS CLI
To accept an invitation to become a GuardDuty member account in the current region
The following accept-invitation example shows how to accept an invitation to become a GuardDuty member account in the current region.

```
aws guardduty accept-invitation \
    --detector-id {{12abc34d567e8fa901bc2d34eexample}} \
    --master-id {{123456789111}} \
    --invitation-id {{d6b94fb03a66ff665f7db8764example}}
```
This command produces no output.
For more information, see [Managing GuardDuty accounts by invitation](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_invitations.html) in the *Amazon GuardDuty User Guide*.
+  For API details, see [AcceptInvitation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/guardduty/accept-invitation.html) in *AWS CLI Command Reference*.

## archive-findings

<a name="guardduty_ArchiveFindings_cli_topic"></a>

The following code example shows how to use archive-findings.

AWS CLI
To archive findings in the current region
The following archive-findings example archives findings in the current region.

```
aws guardduty archive-findings \
    --detector-id {{12abc34d567e8fa901bc2d34eexample}} \
    --finding-ids {{d6b94fb03a66ff665f7db8764example}} {{3eb970e0de00c16ec14e6910fexample}}
```
This command produces no output.
For more information, see [Creating suppression rules in GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/create-suppression-rules-guardduty.html) in the *GuardDuty User Guide*.
+  For API details, see [ArchiveFindings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/guardduty/archive-findings.html) in *AWS CLI Command Reference*.

## create-detector

<a name="guardduty_CreateDetector_cli_topic"></a>

The following code example shows how to use create-detector.

AWS CLI
To enable GuardDuty in the current region
The following create-detector example creates a new detector, which enables GuardDuty, in the current region.

```
aws guardduty create-detector \
    --enable
```
Output:

```
{
    "DetectorId": "b6b992d6d2f48e64bc59180bfexample"
}
```
For more information, see [Enable Amazon GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_settingup.html#guardduty_enable-gd) in the *GuardDuty User Guide*.
+  For API details, see [CreateDetector](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/guardduty/create-detector.html) in *AWS CLI Command Reference*.
