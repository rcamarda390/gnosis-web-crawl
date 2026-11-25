---
title: "Systems Manager examples using AWS CLI: get-command-invocation"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Systems Manager examples using AWS CLI: get-command-invocation."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-40.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-42.md
---

# Systems Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Systems Manager examples using AWS CLI: get-command-invocation.

## get-command-invocation

<a name="ssm_GetCommandInvocation_cli_topic"></a>

The following code example shows how to use get-command-invocation.

AWS CLI
To display the details of a command invocation
The following get-command-invocation example lists all the invocations of the specified command on the specified instance.

```
aws ssm get-command-invocation \
    --command-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --instance-id {{"i-1234567890abcdef0"}}
```
Output:

```
{
    "CommandId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "InstanceId": "i-1234567890abcdef0",
    "Comment": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222:a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
    "DocumentName": "AWS-UpdateSSMAgent",
    "DocumentVersion": "",
    "PluginName": "aws:updateSsmAgent",
    "ResponseCode": 0,
    "ExecutionStartDateTime": "2020-02-19T18:18:03.419Z",
    "ExecutionElapsedTime": "PT0.091S",
    "ExecutionEndDateTime": "2020-02-19T18:18:03.419Z",
    "Status": "Success",
    "StatusDetails": "Success",
    "StandardOutputContent": "Updating amazon-ssm-agent from 2.3.842.0 to latest\nSuccessfully downloaded https://s3.us-west-2.amazonaws.com/amazon-ssm-us-east-2/ssm-agent-manifest.json\namazon-ssm-agent 2.3.842.0 has already been installed, update skipped\n",
    "StandardOutputUrl": "",
    "StandardErrorContent": "",
    "StandardErrorUrl": "",
    "CloudWatchOutputConfig": {
        "CloudWatchLogGroupName": "",
        "CloudWatchOutputEnabled": false
    }
}
```
For more information, see [Understanding Command Statuses](https://docs.aws.amazon.com/systems-manager/latest/userguide/monitor-commands.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [GetCommandInvocation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/get-command-invocation.html) in *AWS CLI Command Reference*.

## get-connection-status

<a name="ssm_GetConnectionStatus_cli_topic"></a>

The following code example shows how to use get-connection-status.

AWS CLI
To display the connection status of a managed instance
The following get-connection-status example returns the connection status of the specified managed instance.

```
aws ssm get-connection-status \
    --target {{i-1234567890abcdef0}}
```
Output:

```
{
    "Target": "i-1234567890abcdef0",
    "Status": "connected"
}
```
For more information, see [AWS Systems Manager Session Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [GetConnectionStatus](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/get-connection-status.html) in *AWS CLI Command Reference*.

## get-default-patch-baseline

<a name="ssm_GetDefaultPatchBaseline_cli_topic"></a>

The following code example shows how to use get-default-patch-baseline.

AWS CLI
Example 1: To display the default Windows patch baseline
The following get-default-patch-baseline example retrieves details for the default patch baseline for Windows Server.

```
aws ssm get-default-patch-baseline
```
Output:

```
{
    "BaselineId": "pb-0713accee01612345",
    "OperatingSystem": "WINDOWS"
}
```
Example 2: To display the default patch baseline for Amazon Linux
The following get-default-patch-baseline example retrieves details for the default patch baseline for Amazon Linux.

```
aws ssm get-default-patch-baseline \
    --operating-system {{AMAZON_LINUX}}
```
Output:

```
{
    "BaselineId": "pb-047c6eb9c8fc12345",
    "OperatingSystem": "AMAZON_LINUX"
}
```
For more information, see About Predefined and Custom Patch Baselines <https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-patch-baselines.html>\_\_ and [Set an Existing Patch Baseline as the Default](https://docs.aws.amazon.com/systems-manager/latest/userguide/set-default-patch-baseline.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [GetDefaultPatchBaseline](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/get-default-patch-baseline.html) in *AWS CLI Command Reference*.
