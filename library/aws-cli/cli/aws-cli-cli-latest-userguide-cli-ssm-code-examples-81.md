---
title: "Systems Manager examples using AWS CLI: stop-automation-execution"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Systems Manager examples using AWS CLI: stop-automation-execution."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-80.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-82.md
---

# Systems Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Systems Manager examples using AWS CLI: stop-automation-execution.

## stop-automation-execution

<a name="ssm_StopAutomationExecution_cli_topic"></a>

The following code example shows how to use stop-automation-execution.

AWS CLI
To stop an automation execution
The following stop-automation-execution example stops an Automation document.

```
aws ssm stop-automation-execution \
    --automation-execution-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Running an Automation Workflow Manually](https://docs.aws.amazon.com/systems-manager/latest/userguide/automation-working-executing-manually.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [StopAutomationExecution](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/stop-automation-execution.html) in *AWS CLI Command Reference*.

## terminate-session

<a name="ssm_TerminateSession_cli_topic"></a>

The following code example shows how to use terminate-session.

AWS CLI
To end a Session Manager session
The following terminate-session example permanently ends a session that was created by the user "Shirley-Rodriguez" and closes the data connection between the Session Manager client and SSM Agent on the instance.

```
aws ssm terminate-session \
    --session-id {{"Shirley-Rodriguez-07a16060613c408b5"}}
```
Output:

```
{
    "SessionId": "Shirley-Rodriguez-07a16060613c408b5"
}
```
For more information, see [Terminate a Session](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager-working-with-sessions-end.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [TerminateSession](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/terminate-session.html) in *AWS CLI Command Reference*.

## unlabel-parameter-version

<a name="ssm_UnlabelParameterVersion_cli_topic"></a>

The following code example shows how to use unlabel-parameter-version.

AWS CLI
To delete parameter labels
The following unlabel-parameter-version example deletes the specified labels from the given parameter version.

```
aws ssm unlabel-parameter-version \
    --name {{"parameterName"}} \
    --parameter-version {{2}} \
    --labels {{"label_1"}} {{"label_2"}} {{"label_3"}}
```
Output:

```
{
    "RemovedLabels": [
        "label_1",
        "label_2",
        "label_3"
    ],
    "InvalidLabels": []
}
```
For more information, see [Delete parameter labels (AWS CLI)](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-paramstore-labels.html#systems-manager-parameter-store-labels-cli-delete) in the *AWS Systems Manager User Guide*.
+  For API details, see [UnlabelParameterVersion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/unlabel-parameter-version.html) in *AWS CLI Command Reference*.
