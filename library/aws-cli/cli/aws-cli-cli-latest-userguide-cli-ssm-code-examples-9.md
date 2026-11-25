---
title: "Systems Manager examples using AWS CLI: delete-inventory"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Systems Manager examples using AWS CLI: delete-inventory."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-10.md
---

# Systems Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Systems Manager examples using AWS CLI: delete-inventory.

## delete-inventory

<a name="ssm_DeleteInventory_cli_topic"></a>

The following code example shows how to use delete-inventory.

AWS CLI
Example 1: To delete a custom inventory type
The following delete-inventory example deletes a custom inventory schema.

```
aws ssm delete-inventory \
    --type-name {{"Custom:RackInfo"}} \
    --schema-delete-option {{"DeleteSchema"}}
```
Output:

```
{
    "DeletionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "TypeName": "Custom:RackInfo",
    "DeletionSummary": {
        "TotalCount": 1,
        "RemainingCount": 1,
        "SummaryItems": [
            {
                "Version": "1.0",
                "Count": 1,
                "RemainingCount": 1
            }
        ]
    }
}
```
For more information, see [Working with custom inventory](https://docs.aws.amazon.com/systems-manager/latest/userguide/inventory-custom.html) in the *AWS Systems Manager User Guide*.
Example 2: To disable a custom inventory type
The following delete-inventory example disables a custom inventory schema.

```
aws ssm delete-inventory \
    --type-name {{"Custom:RackInfo"}} \
    --schema-delete-option {{"DisableSchema"}}
```
Output:

```
{
    "DeletionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "TypeName": "Custom:RackInformation",
    "DeletionSummary": {
        "TotalCount": 0,
        "RemainingCount": 0,
        "SummaryItems": []
    }
}
```
For more information, see [Working with custom inventory](https://docs.aws.amazon.com/systems-manager/latest/userguide/inventory-custom.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [DeleteInventory](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/delete-inventory.html) in *AWS CLI Command Reference*.

## delete-maintenance-window

<a name="ssm_DeleteMaintenanceWindow_cli_topic"></a>

The following code example shows how to use delete-maintenance-window.

AWS CLI
To delete a maintenance window
The following delete-maintenance-window example removes the specified maintenance window.

```
aws ssm delete-maintenance-window \
    --window-id {{"mw-1a2b3c4d5e6f7g8h9"}}
```
Output:

```
{
    "WindowId":"mw-1a2b3c4d5e6f7g8h9"
}
```
For more information, see [Delete a Maintenance Window (AWS CLI)](https://docs.aws.amazon.com/systems-manager/latest/userguide/mw-cli-tutorial-delete-mw.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [DeleteMaintenanceWindow](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/delete-maintenance-window.html) in *AWS CLI Command Reference*.

## delete-parameter

<a name="ssm_DeleteParameter_cli_topic"></a>

The following code example shows how to use delete-parameter.

AWS CLI
To delete a parameter
The following delete-parameter example deletes the specified single parameter.

```
aws ssm delete-parameter \
    --name {{"MyParameter"}}
```
This command produces no output.
For more information, see [Working with Parameter Store](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-working-with.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [DeleteParameter](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/delete-parameter.html) in *AWS CLI Command Reference*.

## delete-parameters

<a name="ssm_DeleteParameters_cli_topic"></a>

The following code example shows how to use delete-parameters.

AWS CLI
To delete a list of parameters
The following delete-parameters example deletes the specified parameters.

```
aws ssm delete-parameters \
    --names {{"MyFirstParameter"}} {{"MySecondParameter"}} {{"MyInvalidParameterName"}}
```
Output:

```
{
    "DeletedParameters": [
        "MyFirstParameter",
        "MySecondParameter"
    ],
    "InvalidParameters": [
        "MyInvalidParameterName"
    ]
}
```
For more information, see [Working with Parameter Store](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-working-with.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [DeleteParameters](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/delete-parameters.html) in *AWS CLI Command Reference*.
