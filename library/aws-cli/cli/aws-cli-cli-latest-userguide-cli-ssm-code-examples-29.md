---
title: "Systems Manager examples using AWS CLI: describe-maintenance-window-schedule (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Systems Manager examples using AWS CLI: describe-maintenance-window-schedule (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-28.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-30.md
---

# Systems Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Systems Manager examples using AWS CLI: describe-maintenance-window-schedule (cont. 1).

## describe-maintenance-window-schedule (cont. 1)

```
aws ssm describe-maintenance-window-schedule \
    --window-id {{mw-0ecb1226dd7b2e9a6}} \
    --filters {{"Key=ScheduledAfter,Values=2020-02-15T06:00:00Z"}}
```
Output:

```
{
    "ScheduledWindowExecutions": [
        {
            "WindowId": "mw-0ecb1226dd7b2e9a6",
            "Name": "My-Maintenance-Window",
            "ExecutionTime": "2020-02-15T16:00Z"
        },
        {
            "WindowId": "mw-0ecb1226dd7b2e9a6",
            "Name": "My-Maintenance-Window",
            "ExecutionTime": "2020-02-16T16:00Z"
        }
    ]
}
```
For more information, see [View Information About Maintenance Windows (AWS CLI)](https://docs.aws.amazon.com/systems-manager/latest/userguide/maintenance-windows-cli-tutorials-describe.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [DescribeMaintenanceWindowSchedule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/describe-maintenance-window-schedule.html) in *AWS CLI Command Reference*.

## describe-maintenance-window-targets

<a name="ssm_DescribeMaintenanceWindowTargets_cli_topic"></a>

The following code example shows how to use describe-maintenance-window-targets.

AWS CLI
Example 1: To list all targets for a Maintenance Window
The following describe-maintenance-window-targets example lists all of the targets for a maintenance window.

```
aws ssm describe-maintenance-window-targets \
    --window-id {{"mw-06cf17cbefEXAMPLE"}}
```
Output:

```
{
    "Targets": [
        {
            "ResourceType": "INSTANCE",
            "OwnerInformation": "Single instance",
            "WindowId": "mw-06cf17cbefEXAMPLE",
            "Targets": [
                {
                    "Values": [
                        "i-0000293ffdEXAMPLE"
                    ],
                    "Key": "InstanceIds"
                }
            ],
            "WindowTargetId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
        },
        {
            "ResourceType": "INSTANCE",
            "OwnerInformation": "Two instances in a list",
            "WindowId": "mw-06cf17cbefEXAMPLE",
            "Targets": [
                {
                    "Values": [
                        "i-0000293ffdEXAMPLE",
                        "i-0cb2b964d3EXAMPLE"
                    ],
                    "Key": "InstanceIds"
                }
            ],
            "WindowTargetId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
        }
    ]
}
```
Example 2: To list all targets for a maintenance window matching a specific owner information value
The following describe-maintenance-window-targets example lists all of the targets for a maintenance window with a specific value.

```
aws ssm describe-maintenance-window-targets \
    --window-id {{"mw-0ecb1226ddEXAMPLE"}} \
    --filters {{"Key=OwnerInformation,Values=CostCenter1"}}
```
Output:

## describe-maintenance-window-targets (cont. 1)

```
{
    "Targets": [
        {
            "WindowId": "mw-0ecb1226ddEXAMPLE",
            "WindowTargetId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "ResourceType": "INSTANCE",
            "Targets": [
                {
                    "Key": "tag:Environment",
                    "Values": [
                        "Prod"
                    ]
                }
            ],
            "OwnerInformation": "CostCenter1",
            "Name": "ProdTarget1"
        }
    ]
}
```
For more information, see [View Information About Maintenance Windows (AWS CLI)](https://docs.aws.amazon.com/systems-manager/latest/userguide/maintenance-windows-cli-tutorials-describe.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [DescribeMaintenanceWindowTargets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/describe-maintenance-window-targets.html) in *AWS CLI Command Reference*.
