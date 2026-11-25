---
title: "AWS IoT examples using AWS CLI: set-v2-logging-level"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: set-v2-logging-level."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-67.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-69.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: set-v2-logging-level.

## set-v2-logging-level

<a name="iot_SetV2LoggingLevel_cli_topic"></a>

The following code example shows how to use set-v2-logging-level.

AWS CLI
To set the logging level for a thing group
The following set-v2-logging-level example sets the logging level to log warnings for the specified thing group.

```
aws iot set-v2-logging-level \
    --log-target "{\"targetType\":\"THING_GROUP\",\"targetName\":\"LightBulbs\"}" \
    --log-level {{WARN}}
```
This command produces no output.
For more information, see [Configure AWS IoT logging](https://docs.aws.amazon.com/iot/latest/developerguide/configure-logging.html#fine-logging-cli) in the *AWS IoT Core Developer Guide*.
+  For API details, see [SetV2LoggingLevel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/set-v2-logging-level.html) in *AWS CLI Command Reference*.

## set-v2-logging-options

<a name="iot_SetV2LoggingOptions_cli_topic"></a>

The following code example shows how to use set-v2-logging-options.

AWS CLI
To set the logging options
The following set-v2-logging-options example sets the default logging verbosity level to ERROR and specifies the ARN to use for logging.

```
aws iot set-v2-logging-options \
    --default-log-level {{ERROR}} \
    --role-arn {{"arn:aws:iam::123456789012:role/service-role/iotLoggingRole"}}
```
This command produces no output.
For more information, see [Configure AWS IoT logging](https://docs.aws.amazon.com/iot/latest/developerguide/configure-logging.html#global-logging-cli) in the *AWS IoT Core Developer Guide*.
+  For API details, see [SetV2LoggingOptions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/set-v2-logging-options.html) in *AWS CLI Command Reference*.

## start-audit-mitigation-actions-task

<a name="iot_StartAuditMitigationActionsTask_cli_topic"></a>

The following code example shows how to use start-audit-mitigation-actions-task.

AWS CLI
To apply a mitigation action to the findings from an audit
The following start-audit-mitigation-actions-task example applies the ResetPolicyVersionAction action (which clears the policy) to the specified single finding.

```
aws iot start-audit-mitigation-actions-task \
    --task-id {{"myActionsTaskId"}} \
    --target "findingIds=[\"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111\"]" \
    --audit-check-to-actions-mapping "IOT_POLICY_OVERLY_PERMISSIVE_CHECK=[\"ResetPolicyVersionAction\"]" \
    --client-request-token {{"adhadhahda"}}
```
Output:

```
{
    "taskId": "myActionsTaskId"
}
```
For more information, see [StartAuditMitigationActionsTask (Mitigation Action Commands)](https://docs.aws.amazon.com/iot/latest/developerguide/mitigation-action-commands.html) in the *AWS IoT Developer Guide*.
+  For API details, see [StartAuditMitigationActionsTask](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/start-audit-mitigation-actions-task.html) in *AWS CLI Command Reference*.

## start-on-demand-audit-task

<a name="iot_StartOnDemandAuditTask_cli_topic"></a>

The following code example shows how to use start-on-demand-audit-task.

AWS CLI
To start an audit right away
The following start-on-demand-audit-task example starts an AWS IoT Device Defender audit and performs three certificate checks.

```
aws iot start-on-demand-audit-task \
    --target-check-names {{CA_CERTIFICATE_EXPIRING_CHECK}} {{DEVICE_CERTIFICATE_EXPIRING_CHECK}} {{REVOKED_CA_CERTIFICATE_STILL_ACTIVE_CHECK}}
```
Output:

```
{
    "taskId": "a3aea009955e501a31b764abe1bebd3d"
}
```
For more information, see [Audit Commands](https://docs.aws.amazon.com/iot/latest/developerguide/AuditCommands.html) in the *AWS IoT Developer Guide*.
+  For API details, see [StartOnDemandAuditTask](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/start-on-demand-audit-task.html) in *AWS CLI Command Reference*.
