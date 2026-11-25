---
title: "Systems Manager examples using AWS CLI: get-maintenance-window-execution-task-invocation"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Systems Manager examples using AWS CLI: get-maintenance-window-execution-task-invocation."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-44.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-46.md
---

# Systems Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Systems Manager examples using AWS CLI: get-maintenance-window-execution-task-invocation.

## get-maintenance-window-execution-task-invocation

<a name="ssm_GetMaintenanceWindowExecutionTaskInvocation_cli_topic"></a>

The following code example shows how to use get-maintenance-window-execution-task-invocation.

AWS CLI
To get information about a maintenance window task invocation
The following get-maintenance-window-execution-task-invocation example lists information about the specified task invocation that is part of the specified maintenance window execution.

```
aws ssm get-maintenance-window-execution-task-invocation \
    --window-execution-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --task-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"}} \
    --invocation-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"}}
```
Output:

```
{
    "Status": "SUCCESS",
    "Parameters": "{\"comment\":\"\",\"documentName\":\"AWS-RunPowerShellScript\",\"instanceIds\":[\"i-1234567890EXAMPLE\"],\"maxConcurrency\":\"1\",\"maxErrors\":\"1\",\"parameters\":{\"executionTimeout\":[\"3600\"],\"workingDirectory\":[\"\"],\"commands\":[\"echo Hello\"]},\"timeoutSeconds\":600}",
    "ExecutionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
    "InvocationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
    "StartTime": 1549998326.421,
    "TaskType": "RUN_COMMAND",
    "EndTime": 1550001931.784,
    "WindowExecutionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "StatusDetails": "Failed",
    "TaskExecutionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
}
```
For more information, see [View Information About Tasks and Task Executions (AWS CLI)](https://docs.aws.amazon.com/systems-manager/latest/userguide/mw-cli-tutorial-task-info.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [GetMaintenanceWindowExecutionTaskInvocation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/get-maintenance-window-execution-task-invocation.html) in *AWS CLI Command Reference*.

## get-maintenance-window-execution-task

<a name="ssm_GetMaintenanceWindowExecutionTask_cli_topic"></a>

The following code example shows how to use get-maintenance-window-execution-task.

AWS CLI
To get information about a maintenance window task execution
The following get-maintenance-window-execution-task example lists information about a task that is part of the specified maintenance window execution.

```
aws ssm get-maintenance-window-execution-task \
    --window-execution-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --task-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"}}
```
Output:
