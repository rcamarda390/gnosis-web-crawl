---
title: "Systems Manager examples using AWS CLI: start-associations-once"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Systems Manager examples using AWS CLI: start-associations-once."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-78.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-80.md
---

# Systems Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Systems Manager examples using AWS CLI: start-associations-once.

## start-associations-once

<a name="ssm_StartAssociationsOnce_cli_topic"></a>

The following code example shows how to use start-associations-once.

AWS CLI
To run an association immediately and only one time
The following start-associations-once example run the specified association immediately and only once. There is no output if the command succeeds.

```
aws ssm start-associations-once \
    --association-ids {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Viewing association histories](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-state-assoc-history.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [StartAssociationsOnce](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/start-associations-once.html) in *AWS CLI Command Reference*.

## start-automation-execution

<a name="ssm_StartAutomationExecution_cli_topic"></a>

The following code example shows how to use start-automation-execution.

AWS CLI
Example 1: To execute an automation document
The following start-automation-execution example runs an Automation document.

```
aws ssm start-automation-execution \
    --document-name {{"AWS-UpdateLinuxAmi"}} \
    --parameters {{"AutomationAssumeRole=arn:aws:iam::123456789012:role/SSMAutomationRole,SourceAmiId=ami-EXAMPLE,IamInstanceProfileName=EC2InstanceRole"}}
```
Output:

```
{
    "AutomationExecutionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Running an Automation Workflow Manually](https://docs.aws.amazon.com/systems-manager/latest/userguide/automation-working-executing-manually.html) in the *AWS Systems Manager User Guide*.
Example 2: To run a shared automation document
The following start-automation-execution example runs a shared Automation document.

```
aws ssm start-automation-execution \
    --document-name {{"arn:aws:ssm:us-west-2:123456789012:document/ExampleDocument"}}
```
Output:

```
{
    "AutomationExecutionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Using shared SSM documents](https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-using-shared.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [StartAutomationExecution](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/start-automation-execution.html) in *AWS CLI Command Reference*.

## start-change-request-execution

<a name="ssm_StartChangeRequestExecution_cli_topic"></a>

The following code example shows how to use start-change-request-execution.

AWS CLI
Example 1: To start a change request
The following start-change-request-execution example starts a change request with minimal options specified.

```
aws ssm start-change-request-execution \
    --change-request-name {{MyChangeRequest}} \
    --document-name {{AWS-HelloWorldChangeTemplate}} \
    --runbooks '{{[{"DocumentName": "AWS-HelloWorld","Parameters": {"AutomationAssumeRole": ["arn:aws:iam:us-west-2:1112223233444:role/MyChangeManagerAssumeRole"]}}]}}' \
    --parameters Approver="JohnDoe",ApproverType="IamUser",ApproverSnsTopicArn="arn:aws:sns:us-west-2:1112223233444:MyNotificationTopic"
```
Output:

```
{
    "AutomationExecutionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
Example 2: To start a change request using an external JSON file
The following start-change-request-execution example starts a change request with multiple options specified in a JSON file.

```
aws ssm start-change-request-execution \
    --cli-input-json {{file://MyChangeRequest.json}}
```
Contents of MyChangeRequest.json:
