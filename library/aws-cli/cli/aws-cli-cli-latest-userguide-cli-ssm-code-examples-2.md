---
title: "Systems Manager examples using AWS CLI: cancel-command"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Systems Manager examples using AWS CLI: cancel-command."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-3.md
---

# Systems Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Systems Manager examples using AWS CLI: cancel-command.

## cancel-command

<a name="ssm_CancelCommand_cli_topic"></a>

The following code example shows how to use cancel-command.

AWS CLI
Example 1: To cancel a command for all instances
The following cancel-command example attempts to cancel the specified command that is already running for all instances.

```
aws ssm cancel-command \
    --command-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
Example 2: To cancel a command for specific instances
The following cancel-command example attempts to cancel a command for the specified instance only.

```
aws ssm cancel-command \
    --command-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --instance-ids {{"i-02573cafcfEXAMPLE"}}
```
This command produces no output.
For more information, see [Canceling a command](https://docs.aws.amazon.com/systems-manager/latest/userguide/cancel-run-command.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [CancelCommand](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/cancel-command.html) in *AWS CLI Command Reference*.

## cancel-maintenance-window-execution

<a name="ssm_CancelMaintenanceWindowExecution_cli_topic"></a>

The following code example shows how to use cancel-maintenance-window-execution.

AWS CLI
To cancel a maintenance window execution
The following cancel-maintenance-window-execution example stops the specified maintenance window execution that is already in progress.

```
aws ssm cancel-maintenance-window-execution \
    --window-execution-id {{j2l8d5b5c-mw66-tk4d-r3g9-1d4d1EXAMPLE}}
```
Output:

```
{
    "WindowExecutionId": "j2l8d5b5c-mw66-tk4d-r3g9-1d4d1EXAMPLE"
}
```
For more information, see [Systems Manager Maintenance Windows Tutorials (AWS CLI)](https://docs.aws.amazon.com/systems-manager/latest/userguide/maintenance-windows-tutorials.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [CancelMaintenanceWindowExecution](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/cancel-maintenance-window-execution.html) in *AWS CLI Command Reference*.

## create-activation

<a name="ssm_CreateActivation_cli_topic"></a>

The following code example shows how to use create-activation.

AWS CLI
To create a managed instance activation
The following create-activation example creates a managed instance activation.

```
aws ssm create-activation \
    --default-instance-name {{"HybridWebServers"}} \
    --iam-role {{"HybridWebServersRole"}} \
    --registration-limit {{5}}
```
Output:

```
{
    "ActivationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "ActivationCode": "dRmgnYaFv567vEXAMPLE"
}
```
For more information, see [Step 4: Create a Managed-Instance Activation for a Hybrid Environment](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-managed-instance-activation.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [CreateActivation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/create-activation.html) in *AWS CLI Command Reference*.

## create-association-batch

<a name="ssm_CreateAssociationBatch_cli_topic"></a>

The following code example shows how to use create-association-batch.

AWS CLI
To create multiple associations
The following create-association-batch example associates a configuration document with multiple instances. The output returns a list of successful and failed operations, if applicable.

```
aws ssm create-association-batch \
    --entries {{"Name=AWS-UpdateSSMAgent,InstanceId=i-1234567890abcdef0"}} {{"Name=AWS-UpdateSSMAgent,InstanceId=i-9876543210abcdef0"}}
```
Output:
