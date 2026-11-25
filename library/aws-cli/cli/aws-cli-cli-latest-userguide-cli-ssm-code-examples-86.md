---
title: "Systems Manager examples using AWS CLI: update-managed-instance-role"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Systems Manager examples using AWS CLI: update-managed-instance-role."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-85.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-87.md
---

# Systems Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Systems Manager examples using AWS CLI: update-managed-instance-role.

## update-managed-instance-role

<a name="ssm_UpdateManagedInstanceRole_cli_topic"></a>

The following code example shows how to use update-managed-instance-role.

AWS CLI
To update the IAM role of a managed instance
The following update-managed-instance-role example updates the IAM instance profile of a managed instance.

```
aws ssm update-managed-instance-role \
    --instance-id {{"mi-08ab247cdfEXAMPLE"}} \
    --iam-role {{"ExampleRole"}}
```
This command produces no output.
For more information, see [Step 4: Create an IAM Instance Profile for Systems Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/setup-instance-profile.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [UpdateManagedInstanceRole](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/update-managed-instance-role.html) in *AWS CLI Command Reference*.

## update-ops-item

<a name="ssm_UpdateOpsItem_cli_topic"></a>

The following code example shows how to use update-ops-item.

AWS CLI
To update an OpsItem
The following update-ops-item example updates the description, priority, and category for an OpsItem. In addition, the command specifies an SNS topic where the notifications are sent when this OpsItem is edited or changed.

```
aws ssm update-ops-item \
    --ops-item-id {{"oi-287b5EXAMPLE"}} \
    --description {{"Primary OpsItem for failover event 2020-01-01-fh398yf"}} \
    --priority {{2}} \
    --category {{"Security"}} \
    --notifications {{"Arn=arn:aws:sns:us-west-2:123456789012:my-us-east-2-topic"}}
```
This command produces no output.
For more information, see [Working with OpsItems](https://docs.aws.amazon.com/systems-manager/latest/userguide/OpsCenter-working-with-OpsItems.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [UpdateOpsItem](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/update-ops-item.html) in *AWS CLI Command Reference*.

## update-patch-baseline

<a name="ssm_UpdatePatchBaseline_cli_topic"></a>

The following code example shows how to use update-patch-baseline.

AWS CLI
Example 1: To update a patch baseline
The following update-patch-baseline example adds the specified two patches as rejected and one patch as approved to the specified patch baseline.

```
aws ssm update-patch-baseline \
    --baseline-id {{"pb-0123456789abcdef0"}} \
    --rejected-patches {{"KB2032276"}} {{"MS10-048"}} \
    --approved-patches {{"KB2124261"}}
```
Output:

```
{
    "BaselineId": "pb-0123456789abcdef0",
    "Name": "WindowsPatching",
    "OperatingSystem": "WINDOWS",
    "GlobalFilters": {
        "PatchFilters": []
    },
    "ApprovalRules": {
        "PatchRules": [
            {
                "PatchFilterGroup": {
                    "PatchFilters": [
                        {
                            "Key": "PRODUCT",
                            "Values": [
                                "WindowsServer2016"
                            ]
                        }
                    ]
                },
                "ComplianceLevel": "CRITICAL",
                "ApproveAfterDays": 0,
                "EnableNonSecurity": false
            }
        ]
    },
    "ApprovedPatches": [
        "KB2124261"
    ],
    "ApprovedPatchesComplianceLevel": "UNSPECIFIED",
    "ApprovedPatchesEnableNonSecurity": false,
    "RejectedPatches": [
        "KB2032276",
        "MS10-048"
    ],
    "RejectedPatchesAction": "ALLOW_AS_DEPENDENCY",
    "CreatedDate": 1550244180.465,
    "ModifiedDate": 1550244180.465,
    "Description": "Patches for Windows Servers",
    "Sources": []
}
```
For more information, see [Updating or deleting a custom patch baseline](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-update-or-delete-a-patch-baseline.html) in the *AWS Systems Manager User Guide*.
Example 2: To rename a patch baseline
The following update-patch-baseline example renames the specified patch baseline.

## update-patch-baseline (cont. 1)

```
aws ssm update-patch-baseline \
    --baseline-id {{"pb-0713accee01234567"}} \
    --name {{"Windows-Server-2012-R2-Important-and-Critical-Security-Updates"}}
```
Output:
