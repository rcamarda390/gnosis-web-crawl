---
title: "AWS IoT examples using AWS CLI: attach-thing-principal"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: attach-thing-principal."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-4.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: attach-thing-principal.

## attach-thing-principal

<a name="iot_AttachThingPrincipal_cli_topic"></a>

The following code example shows how to use attach-thing-principal.

AWS CLI
To attach a certificate to your thing
The following attach-thing-principal example attaches a certificate to the MyTemperatureSensor thing. The certificate is identified by an ARN. You can find the ARN for a certificate in the AWS IoT console.

```
aws iot attach-thing-principal \
    --thing-name {{MyTemperatureSensor}} \
    --principal {{arn:aws:iot:us-west-2:123456789012:cert/2e1eb273792174ec2b9bf4e9b37e6c6c692345499506002a35159767055278e8}}
```
This command produces no output.
For more information, see [How to Manage Things with the Registry](https://docs.aws.amazon.com/iot/latest/developerguide/thing-registry.html) in the *AWS IoT Developers Guide*.
+  For API details, see [AttachThingPrincipal](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/attach-thing-principal.html) in *AWS CLI Command Reference*.

## cancel-audit-mitigation-actions-task

<a name="iot_CancelAuditMitigationActionsTask_cli_topic"></a>

The following code example shows how to use cancel-audit-mitigation-actions-task.

AWS CLI
To cancel an audit mitigation actions task
The following cancel-audit-mitigation-actions-task example cancels the application of mitigation actions for the specified task. You cannot cancel tasks that are already completed.

```
aws iot cancel-audit-mitigation-actions-task \
    --task-id {{"myActionsTaskId"}}
```
This command produces no output.
For more information, see [CancelAuditMitigationActionsTask (Mitigation Action Commands)](https://docs.aws.amazon.com/iot/latest/developerguide/mitigation-action-commands.html) in the *AWS IoT Developer Guide*.
+  For API details, see [CancelAuditMitigationActionsTask](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/cancel-audit-mitigation-actions-task.html) in *AWS CLI Command Reference*.

## cancel-audit-task

<a name="iot_CancelAuditTask_cli_topic"></a>

The following code example shows how to use cancel-audit-task.

AWS CLI
To cancel an audit task
The following cancel-audit-task example cancels an audit task with the specified task ID. You cannot cancel a task that is complete.

```
aws iot cancel-audit-task \
    --task-id {{a3aea009955e501a31b764abe1bebd3d}}
```
This command produces no output.
For more information, see [Audit Commands](https://docs.aws.amazon.com/iot/latest/developerguide/AuditCommands.html) in the *AWS IoT Developer Guide*.
+  For API details, see [CancelAuditTask](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/cancel-audit-task.html) in *AWS CLI Command Reference*.

## cancel-certificate-transfer

<a name="iot_CancelCertificateTransfer_cli_topic"></a>

The following code example shows how to use cancel-certificate-transfer.

AWS CLI
To cancel the transfer a certificate to a different AWS account
The following cancel-certificate-transfer example cancels the transfer of the specified certificate transfer. The certificate is identified by a certificate ID. You can find the ID for a certificate in the AWS IoT console.

```
aws iot cancel-certificate-transfer \
    --certificate-id {{f0f33678c7c9a046e5cc87b2b1a58dfa0beec26db78addd5e605d630e05c7fc8}}
```
This command produces no output.
For more information, see [Transfer a certificate to another account](https://docs.aws.amazon.com/iot/latest/developerguide/transfer-cert.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [CancelCertificateTransfer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/cancel-certificate-transfer.html) in *AWS CLI Command Reference*.
