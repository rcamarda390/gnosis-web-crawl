---
title: "AWS IoT examples using AWS CLI: list-audit-findings (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: list-audit-findings (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-47.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-49.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: list-audit-findings (cont. 2).

## list-audit-findings (cont. 2)

For more information, see [Audit Commands](https://docs.aws.amazon.com/iot/latest/developerguide/AuditCommands.html) in the *AWS IoT Developer Guide*.
+  For API details, see [ListAuditFindings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/list-audit-findings.html) in *AWS CLI Command Reference*.

## list-audit-mitigation-actions-executions

<a name="iot_ListAuditMitigationActionsExecutions_cli_topic"></a>

The following code example shows how to use list-audit-mitigation-actions-executions.

AWS CLI
To list the details of an audit mitigation action execution
The following list-audit-mitigation-actions-executions example lists the details for the mitigation action task with the specified taskId and for the specified finding. An audit mitigation action task applies a mitigation action to one or more findings from an AWS IoT Device Defender audit.

```
aws iot list-audit-mitigation-actions-executions \
    --task-id {{myActionsTaskId}} \
    --finding-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "actionsExecutions": [
        {
            "taskId": "myActionsTaskId",
            "findingId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "actionName": "ResetPolicyVersionAction",
            "actionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "status": "COMPLETED",
            "startTime": "2019-12-10T15:19:13.279000-08:00",
            "endTime": "2019-12-10T15:19:13.337000-08:00"
        }
    ]
}
```
For more information, see [ListAuditMitigationActionsExecutions (Mitigation Action Commands)](https://docs.aws.amazon.com/iot/latest/developerguide/mitigation-action-commands.html) in the *AWS IoT Developer Guide*.
+  For API details, see [ListAuditMitigationActionsExecutions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/list-audit-mitigation-actions-executions.html) in *AWS CLI Command Reference*.

## list-audit-mitigation-actions-tasks

<a name="iot_ListAuditMitigationActionsTasks_cli_topic"></a>

The following code example shows how to use list-audit-mitigation-actions-tasks.

AWS CLI
To list audit mitigation action tasks
The following list-audit-mitigation-actions-tasks example lists the mitigation actions that were applied to findings within the specified time period.

```
aws iot list-audit-mitigation-actions-tasks \
    --start-time {{1594157400}} \
    --end-time {{1594157430}}
```
Output:

```
{
    "tasks": [
        {
                "taskId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                "startTime": "2020-07-07T14:30:15.172000-07:00",
            "taskStatus": "COMPLETED"
        }
    ]
}
```
For more information, see [ListAuditMitigationActionsTasks (Mitigation Action Commands)](https://docs.aws.amazon.com/iot/latest/developerguide/mitigation-action-commands.html) in the *AWS IoT Developer Guide*.
+  For API details, see [ListAuditMitigationActionsTasks](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/list-audit-mitigation-actions-tasks.html) in *AWS CLI Command Reference*.

## list-audit-suppressions

<a name="iot_ListAuditSuppressions_cli_topic"></a>

The following code example shows how to use list-audit-suppressions.

AWS CLI
To list all audit finding suppressions
The following list-audit-suppressions example lists all active audit finding suppressions.

```
aws iot list-audit-suppressions
```
Output:

```
{
    "suppressions": [
        {
        "checkName": "DEVICE_CERTIFICATE_EXPIRING_CHECK",
            "resourceIdentifier": {
                "deviceCertificateId": "c7691e<shortened>"
            },
        "expirationDate": 1597881600.0,
        "suppressIndefinitely": false
        }
    ]
}
```
For more information, see [Audit finding suppressions](https://docs.aws.amazon.com/iot/latest/developerguide/audit-finding-suppressions.html) in the *AWS IoT Developers Guide*.
+  For API details, see [ListAuditSuppressions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/list-audit-suppressions.html) in *AWS CLI Command Reference*.
