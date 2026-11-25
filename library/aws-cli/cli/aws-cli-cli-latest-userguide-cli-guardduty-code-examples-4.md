---
title: "GuardDuty examples using AWS CLI: delete-detector"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_guardduty_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use GuardDuty examples using AWS CLI: delete-detector."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-guardduty-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-guardduty-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-guardduty-code-examples-5.md
---

# GuardDuty examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_guardduty_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GuardDuty examples using AWS CLI: delete-detector.

## delete-detector

<a name="guardduty_DeleteDetector_cli_topic"></a>

The following code example shows how to use delete-detector.

AWS CLI
To delete a detector, and disable GuardDuty, in the current region.
The following delete-detector example deletes a detector. If successful, this disables GuardDuty in the region associated with that detector.

```
aws guardduty delete-detector \
    --detector-id {{b6b992d6d2f48e64bc59180bfexample}}
```
This command produces no output.
For more information, see [Suspending or disabling GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_suspend-disable.html) in the *GuardDuty User Guide*.
+  For API details, see [DeleteDetector](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/guardduty/delete-detector.html) in *AWS CLI Command Reference*.

## delete-filter

<a name="guardduty_DeleteFilter_cli_topic"></a>

The following code example shows how to use delete-filter.

AWS CLI
To delete an existing filter in the current region
The following delete-filter example deletes a filter.

```
aws guardduty delete-filter \
    --detector-id {{b6b992d6d2f48e64bc59180bfexample}} \
    --filter-name {{byebyeFilter}}
```
This command produces no output.
For more information, see [Filtering findings in GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_filter-findings.html) in the *Amazon GuardDuty User Guide*.
+  For API details, see [DeleteFilter](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/guardduty/delete-filter.html) in *AWS CLI Command Reference*.

## disable-organization-admin-account

<a name="guardduty_DisableOrganizationAdminAccount_cli_topic"></a>

The following code example shows how to use disable-organization-admin-account.

AWS CLI
To remove an account as the delegated administrator for GuardDuty within your organization
The following disable-organization-admin-account example removes an account as the delegated administrator for GuardDuty.

```
aws guardduty disable-organization-admin-account \
    --admin-account-id {{123456789012}}
```
This command produces no output.
For more information, see [Managing accounts with AWS organizations](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_organizations.html) in the *GuardDuty User Guide*.
+  For API details, see [DisableOrganizationAdminAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/guardduty/disable-organization-admin-account.html) in *AWS CLI Command Reference*.

## disassociate-from-master-account

<a name="guardduty_DisassociateFromMasterAccount_cli_topic"></a>

The following code example shows how to use disassociate-from-master-account.

AWS CLI
To disassociate from your current administrator account in the current region
The following disassociate-from-master-account example disassociates your account from the current GuardDuty administrator account in the current AWS region.

```
aws guardduty disassociate-from-master-account \
    --detector-id {{d4b040365221be2b54a6264dcexample}}
```
This command produces no output.
For more information, see [Understanding the relationship between GuardDuty administrator account and member accounts](https://docs.aws.amazon.com/guardduty/latest/ug/administrator_member_relationships.html) in the *GuardDuty User Guide*.
+  For API details, see [DisassociateFromMasterAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/guardduty/disassociate-from-master-account.html) in *AWS CLI Command Reference*.
