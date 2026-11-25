---
title: "Systems Manager examples using AWS CLI: update-maintenance-window-task"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Systems Manager examples using AWS CLI: update-maintenance-window-task."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-84.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-86.md
---

# Systems Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Systems Manager examples using AWS CLI: update-maintenance-window-task.

## update-maintenance-window-task

<a name="ssm_UpdateMaintenanceWindowTask_cli_topic"></a>

The following code example shows how to use update-maintenance-window-task.

AWS CLI
To update a maintenance window task
The following update-maintenance-window-task example updates the service role for a maintenance window task.

```
aws ssm update-maintenance-window-task \
    --window-id {{"mw-0c5ed765acEXAMPLE"}} \
    --window-task-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --service-role-arn {{"arn:aws:iam::123456789012:role/aws-service-role/ssm.amazonaws.com/AWSServiceRoleForAmazonSSM"}}
```
Output:

```
{
    "ServiceRoleArn": "arn:aws:iam::123456789012:role/aws-service-role/ssm.amazonaws.com/AWSServiceRoleForAmazonSSM",
    "MaxErrors": "1",
    "TaskArn": "AWS-UpdateEC2Config",
    "MaxConcurrency": "1",
    "WindowTaskId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "TaskParameters": {},
    "Priority": 1,
    "TaskInvocationParameters": {
        "RunCommand": {
            "TimeoutSeconds": 600,
            "Parameters": {
                "allowDowngrade": [
                    "false"
                ]
            }
        }
    },
    "WindowId": "mw-0c5ed765acEXAMPLE",
    "Description": "UpdateEC2Config",
    "Targets": [
        {
            "Values": [
                "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
            ],
            "Key": "WindowTargetIds"
        }
    ],
    "Name": "UpdateEC2Config"
}
```
For more information, see [Update a Maintenance Window (AWS CLI)](https://docs.aws.amazon.com/systems-manager/latest/userguide/maintenance-windows-cli-tutorials-update.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [UpdateMaintenanceWindowTask](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/update-maintenance-window-task.html) in *AWS CLI Command Reference*.

## update-maintenance-window

<a name="ssm_UpdateMaintenanceWindow_cli_topic"></a>

The following code example shows how to use update-maintenance-window.

AWS CLI
Example 1: To update a maintenance window
The following update-maintenance-window example updates the name of a maintenance window.

```
aws ssm update-maintenance-window \
    --window-id {{"mw-1a2b3c4d5e6f7g8h9"}} \
    --name {{"My-Renamed-MW"}}
```
Output:

```
{
    "Cutoff": 1,
    "Name": "My-Renamed-MW",
    "Schedule": "cron(0 16 ? * TUE *)",
    "Enabled": true,
    "AllowUnassociatedTargets": true,
    "WindowId": "mw-1a2b3c4d5e6f7g8h9",
    "Duration": 4
}
```
Example 2: To disable a maintenance window
The following update-maintenance-window example disables a maintenance window.

```
aws ssm update-maintenance-window \
    --window-id {{"mw-1a2b3c4d5e6f7g8h9"}} \
    --no-enabled
```
Output:

```
{
    "Cutoff": 1,
    "Name": "My-Renamed-MW",
    "Schedule": "cron(0 16 ? * TUE *)",
    "Enabled": false,
    "AllowUnassociatedTargets": true,
    "WindowId": "mw-1a2b3c4d5e6f7g8h9",
    "Duration": 4
}
```
Example 3: To enable a maintenance window
The following update-maintenance-window example enables a maintenance window.

```
aws ssm update-maintenance-window \
    --window-id {{"mw-1a2b3c4d5e6f7g8h9"}} \
    --enabled
```
Output:

```
{
    "Cutoff": 1,
    "Name": "My-Renamed-MW",
    "Schedule": "cron(0 16 ? * TUE *)",
    "Enabled": true,
    "AllowUnassociatedTargets": true,
    "WindowId": "mw-1a2b3c4d5e6f7g8h9",
    "Duration": 4
}
```
For more information, see [Update a Maintenance Window (AWS CLI)](https://docs.aws.amazon.com/systems-manager/latest/userguide/maintenance-windows-cli-tutorials-update.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [UpdateMaintenanceWindow](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/update-maintenance-window.html) in *AWS CLI Command Reference*.
