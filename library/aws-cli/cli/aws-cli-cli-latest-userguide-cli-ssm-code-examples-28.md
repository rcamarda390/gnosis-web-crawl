---
title: "Systems Manager examples using AWS CLI: describe-maintenance-window-executions (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Systems Manager examples using AWS CLI: describe-maintenance-window-executions (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-27.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-29.md
---

# Systems Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Systems Manager examples using AWS CLI: describe-maintenance-window-executions (cont. 1).

## describe-maintenance-window-executions (cont. 1)

```
{
    "WindowExecutions": [
        {
            "WindowId": "mw-ab12cd34efEXAMPLE",
            "WindowExecutionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "Status": "FAILED",
            "StatusDetails": "One or more tasks in the orchestration failed.",
            "StartTime": "2021-08-02T11:00:00.000000-07:00",
            "EndTime": "2021-08-02T11:22:36.190000-07:00"
        }
    ]
}
```
Example 3: To list all executions for a maintenance window after a specified date
The following describe-maintenance-window-executions example lists all of the executions for the specified maintenance window after the specified date.

```
aws ssm describe-maintenance-window-executions \
    --window-id {{"mw-ab12cd34efEXAMPLE"}} \
    --filters {{"Key=ExecutedAfter,Values=2021-08-04T00:00:00Z"}}
```
Output:

```
{
    "WindowExecutions": [
        {
            "WindowId": "mw-ab12cd34efEXAMPLE",
            "WindowExecutionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "Status": "IN_PROGRESS",
            "StartTime": "2021-08-04T11:00:00.000000-07:00"
        }
    ]
}
```
For more information, see [View information about tasks and task executions (AWS CLI)](https://docs.aws.amazon.com/systems-manager/latest/userguide/mw-cli-tutorial-task-info.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [DescribeMaintenanceWindowExecutions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/describe-maintenance-window-executions.html) in *AWS CLI Command Reference*.

## describe-maintenance-window-schedule

<a name="ssm_DescribeMaintenanceWindowSchedule_cli_topic"></a>

The following code example shows how to use describe-maintenance-window-schedule.

AWS CLI
Example 1: To list upcoming executions for a maintenance window
The following describe-maintenance-window-schedule example lists all upcoming executions for the specified maintenance window.

```
aws ssm describe-maintenance-window-schedule \
    --window-id {{mw-ab12cd34efEXAMPLE}}
```
Output:

```
{
    "ScheduledWindowExecutions": [
        {
            "WindowId": "mw-ab12cd34efEXAMPLE",
            "Name": "My-First-Maintenance-Window",
            "ExecutionTime": "2020-02-19T16:00Z"
        },
        {
            "WindowId": "mw-ab12cd34efEXAMPLE",
            "Name": "My-First-Maintenance-Window",
            "ExecutionTime": "2020-02-26T16:00Z"
        }
    ]
}
```
Example 2: To list all upcoming executions for a maintenance window before a specified date
The following describe-maintenance-window-schedule example lists all upcoming executions for the specified maintenance window that occur before the specified date.

```
aws ssm describe-maintenance-window-schedule \
    --window-id {{mw-0ecb1226dd7b2e9a6}} \
    --filters {{"Key=ScheduledBefore,Values=2020-02-15T06:00:00Z"}}
```
Output:

```
{
    "ScheduledWindowExecutions": [
        {
            "WindowId": "mw-0ecb1226dd7b2e9a6",
            "Name": "My-Maintenance-Window",
            "ExecutionTime": "2020-02-13T16:00Z"
        },
        {
            "WindowId": "mw-0ecb1226dd7b2e9a6",
            "Name": "My-Maintenance-Window",
            "ExecutionTime": "2020-02-14T16:00Z"
        }
    ]
}
```
Example 3: To list all upcoming executions for a maintenance window after a specified date
The following describe-maintenance-window-schedule example lists all upcoming executions for the specified maintenance window that occur after the specified date.
