---
title: "AWS IoT examples using AWS CLI: delete-domain-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: delete-domain-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-19.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-21.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: delete-domain-configuration.

## delete-domain-configuration

<a name="iot_DeleteDomainConfiguration_cli_topic"></a>

The following code example shows how to use delete-domain-configuration.

AWS CLI
To delete a domain configuration
The following delete-domain-configuration example deletes a domain configuration named additionalDataDomain from your AWS account.

```
aws iot delete-domain-configuration \
    --domain-configuration-name {{"additionalDataDomain"}}
```
This command produces no output.
For more information, see [Configurable Endpoints](https://docs.aws.amazon.com/iot/latest/developerguide/iot-custom-endpoints-configurable-aws.html) in the *AWS IoT Developer Guide*.
+  For API details, see [DeleteDomainConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-domain-configuration.html) in *AWS CLI Command Reference*.

## delete-dynamic-thing-group

<a name="iot_DeleteDynamicThingGroup_cli_topic"></a>

The following code example shows how to use delete-dynamic-thing-group.

AWS CLI
To delete a dynamic thing group
The following delete-dynamic-thing-group example deletes the specified dynamic thing group.

```
aws iot delete-dynamic-thing-group \
    --thing-group-name {{"RoomTooWarm"}}
```
This command produces no output.
For more information, see [Dynamic Thing Groups](https://docs.aws.amazon.com/iot/latest/developerguide/dynamic-thing-groups.html) in the *AWS IoT Developers Guide*.
+  For API details, see [DeleteDynamicThingGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-dynamic-thing-group.html) in *AWS CLI Command Reference*.

## delete-job-execution

<a name="iot_DeleteJobExecution_cli_topic"></a>

The following code example shows how to use delete-job-execution.

AWS CLI
To delete a job execution
The following delete-job-execution example deletes the job execution of the specified job on a device. Use describe-job-execution to get the execution number.

```
aws iot delete-job-execution \
    --job-id {{"example-job-02"}} \
    --thing-name {{"MyRaspberryPi"}} \
    --execution-number {{1}}
```
This command produces no output.
For more information, see [Creating and Managing Jobs (CLI)](https://docs.aws.amazon.com/iot/latest/developerguide/manage-job-cli.html) in the *AWS IoT Developer Guide*.
+  For API details, see [DeleteJobExecution](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-job-execution.html) in *AWS CLI Command Reference*.

## delete-job

<a name="iot_DeleteJob_cli_topic"></a>

The following code example shows how to use delete-job.

AWS CLI
To delete a job
The following delete-job example deletes the specified job. By specifying the --force option, the job is deleted even if the status is IN_PROGRESS.

```
aws iot delete-job \
    --job-id {{"example-job-04"}} \
    --force
```
This command produces no output.
For more information, see [Creating and Managing Jobs (CLI)](https://docs.aws.amazon.com/iot/latest/developerguide/manage-job-cli.html) in the *AWS IoT Developer Guide*.
+  For API details, see [DeleteJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-job.html) in *AWS CLI Command Reference*.

## delete-mitigation-action

<a name="iot_DeleteMitigationAction_cli_topic"></a>

The following code example shows how to use delete-mitigation-action.

AWS CLI
To delete a mitigation action
The following delete-mitigation-action example deletes the specified mitigation action.

```
aws iot delete-mitigation-action \
    --action-name {{AddThingsToQuarantineGroup1Action}}
```
This command produces no output.
For more information, see [DeleteMitigationAction (Mitigation Action Commands)](https://docs.aws.amazon.com/iot/latest/developerguide/mitigation-action-commands.html) in the *AWS IoT Developer Guide*.
+  For API details, see [DeleteMitigationAction](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-mitigation-action.html) in *AWS CLI Command Reference*.
