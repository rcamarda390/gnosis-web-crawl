---
title: "Systems Manager examples using AWS CLI: deregister-target-from-maintenance-window"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Systems Manager examples using AWS CLI: deregister-target-from-maintenance-window."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-12.md
---

# Systems Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Systems Manager examples using AWS CLI: deregister-target-from-maintenance-window.

## deregister-target-from-maintenance-window

<a name="ssm_DeregisterTargetFromMaintenanceWindow_cli_topic"></a>

The following code example shows how to use deregister-target-from-maintenance-window.

AWS CLI
To remove a target from a maintenance window
The following deregister-target-from-maintenance-window example removes the specified target from the specified maintenance window.

```
aws ssm deregister-target-from-maintenance-window \
    --window-id {{"mw-ab12cd34efEXAMPLE"}} \
    --window-target-id {{"1a2b3c4d-1a2b-1a2b-1a2b-1a2b3c4d-1a2"}}
```
Output:

```
{
    "WindowId":"mw-ab12cd34efEXAMPLE",
    "WindowTargetId":"1a2b3c4d-1a2b-1a2b-1a2b-1a2b3c4d-1a2"
}
```
For more information, see [Update a Maintenance Window (AWS CLI)](https://docs.aws.amazon.com/systems-manager/latest/userguide/maintenance-windows-cli-tutorials-update.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [DeregisterTargetFromMaintenanceWindow](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/deregister-target-from-maintenance-window.html) in *AWS CLI Command Reference*.

## deregister-task-from-maintenance-window

<a name="ssm_DeregisterTaskFromMaintenanceWindow_cli_topic"></a>

The following code example shows how to use deregister-task-from-maintenance-window.

AWS CLI
To remove a task from a maintenance window
The following deregister-task-from-maintenance-window example removes the specified task from the specified maintenance window.

```
aws ssm deregister-task-from-maintenance-window \
    --window-id {{"mw-ab12cd34efEXAMPLE"}} \
    --window-task-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
Output:

```
{
    "WindowTaskId":"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "WindowId":"mw-ab12cd34efEXAMPLE"
}
```
For more information, see [Systems Manager Maintenance Windows Tutorials (AWS CLI)](https://docs.aws.amazon.com/systems-manager/latest/userguide/maintenance-windows-tutorials.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [DeregisterTaskFromMaintenanceWindow](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/deregister-task-from-maintenance-window.html) in *AWS CLI Command Reference*.

## describe-activations

<a name="ssm_DescribeActivations_cli_topic"></a>

The following code example shows how to use describe-activations.

AWS CLI
To describe activations
The following describe-activations example lists details about the activations in your AWS account.

```
aws ssm describe-activations
```
Output:

```
{
    "ActivationList": [
        {
            "ActivationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "Description": "Example1",
            "IamRole": "HybridWebServersRole",
            "RegistrationLimit": 5,
            "RegistrationsCount": 5,
            "ExpirationDate": 1584316800.0,
            "Expired": false,
            "CreatedDate": 1581954699.792
        },
        {
            "ActivationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Description": "Example2",
            "IamRole": "HybridDatabaseServersRole",
            "RegistrationLimit": 5,
            "RegistrationsCount": 5,
            "ExpirationDate": 1580515200.0,
            "Expired": true,
            "CreatedDate": 1578064132.002
        }
    ]
}
```
For more information, see [Step 4: Create a Managed-Instance Activation for a Hybrid Environment](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-managed-instance-activation.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [DescribeActivations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/describe-activations.html) in *AWS CLI Command Reference*.
