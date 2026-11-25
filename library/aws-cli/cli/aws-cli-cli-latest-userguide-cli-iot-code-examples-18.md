---
title: "AWS IoT examples using AWS CLI: create-topic-rule"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: create-topic-rule."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-17.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-19.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: create-topic-rule.

## create-topic-rule

<a name="iot_CreateTopicRule_cli_topic"></a>

The following code example shows how to use create-topic-rule.

AWS CLI
To create a rule that sends an Amazon SNS alert
The following create-topic-rule example creates a rule that sends an Amazon SNS message when soil moisture level readings, as found in a device shadow, are low.

```
aws iot create-topic-rule \
    --rule-name {{"LowMoistureRule"}} \
    --topic-rule-payload {{file://plant-rule.json}}
```
Contents of plant-rule.json:

```
{
    "sql": "SELECT * FROM '$aws/things/MyRPi/shadow/update/accepted' WHERE state.reported.moisture = 'low'\n",
    "description": "Sends an alert whenever soil moisture level readings are too low.",
    "ruleDisabled": false,
    "awsIotSqlVersion": "2016-03-23",
    "actions": [
        {
            "sns": {
                "targetArn": "arn:aws:sns:us-west-2:123456789012:MyRPiLowMoistureTopic",
                "roleArn": "arn:aws:iam::123456789012:role/service-role/MyRPiLowMoistureTopicRole",
                "messageFormat": "RAW"
            }
        }
    ]
}
```
This command produces no output.
For more information, see [Creating an AWS IoT Rule](https://docs.aws.amazon.com/iot/latest/developerguide/iot-create-rule.html) in the *AWS IoT Developers Guide*.
+  For API details, see [CreateTopicRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/create-topic-rule.html) in *AWS CLI Command Reference*.

## delete-account-audit-configuration

<a name="iot_DeleteAccountAuditConfiguration_cli_topic"></a>

The following code example shows how to use delete-account-audit-configuration.

AWS CLI
To disable all audit checks for your AWS account
The following delete-account-audit-configuration example restores the default settings for AWS IoT Device Defender for this account, disabling all audit checks and clearing configuration data. It also deletes any scheduled audits for this account. Use this command with caution.

```
aws iot delete-account-audit-configuration \
    --delete-scheduled-audits
```
This command produces no output.
For more information, see [Audit Commands](https://docs.aws.amazon.com/iot/latest/developerguide/AuditCommands.html) in the *AWS IoT Developer Guide*.
+  For API details, see [DeleteAccountAuditConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-account-audit-configuration.html) in *AWS CLI Command Reference*.

## delete-audit-suppression

<a name="iot_DeleteAuditSuppression_cli_topic"></a>

The following code example shows how to use delete-audit-suppression.

AWS CLI
To delete an audit finding suppression
The following delete-audit-suppression example deletes an audit finding suppression for DEVICE\_CERTIFICATE\_EXPIRING\_CHECK.

```
aws iot delete-audit-suppression \
    --check-name {{DEVICE_CERTIFICATE_EXPIRING_CHECK}} \
    --resource-identifier deviceCertificateId="c7691e8b4a5f7d9e8c6b3a2f1e0d9c8b7a6f5e4d3c2b1a0f9e8d7c6b5a4f3e2d"
```
This command produces no output.
For more information, see [Audit finding suppressions](https://docs.aws.amazon.com/iot/latest/developerguide/audit-finding-suppressions.html) in the *AWS IoT Developers Guide*.
+  For API details, see [DeleteAuditSuppression](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-audit-suppression.html) in *AWS CLI Command Reference*.

## delete-authorizer

<a name="iot_DeleteAuthorizer_cli_topic"></a>

The following code example shows how to use delete-authorizer.

AWS CLI
To delete a custom authorizer
The following delete-authorizer example deletes the authorizer named CustomAuthorizer. A custom authorizer must be in the INACTIVE state before you can delete it.

```
aws iot delete-authorizer \
    --authorizer-name {{CustomAuthorizer}}
```
This command produces no output.
For more information, see [Creating and managing custom authorizers (CLI)](https://docs.aws.amazon.com/iot/latest/developerguide/config-custom-auth.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [DeleteAuthorizer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-authorizer.html) in *AWS CLI Command Reference*.
