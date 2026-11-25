---
title: "AWS IoT examples using AWS CLI: update-account-audit-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: update-account-audit-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-70.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-72.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: update-account-audit-configuration.

## update-account-audit-configuration

<a name="iot_UpdateAccountAuditConfiguration_cli_topic"></a>

The following code example shows how to use update-account-audit-configuration.

AWS CLI
Example 1: To enable Amazon SNS notifications for audit notifications
The following update-account-audit-configuration example enables Amazon SNS notifications for AWS IoT Device Defender audit notifications, specifying a target and the role used to write to that target.

```
aws iot update-account-audit-configuration \
    --audit-notification-target-configurations "SNS={targetArn=\"arn:aws:sns:us-west-2:123456789012:ddaudits\",roleArn=\"arn:aws:iam::123456789012:role/service-role/AWSIoTDeviceDefenderAudit\",enabled=true}"
```
This command produces no output.
Example 2: To enable an audit check
The following update-account-audit-configuration example enables the AWS IoT Device Defender audit check named AUTHENTICATED_COGNITO_ROLE_OVERLY_PERMISSIVE_CHECK. You cannot disable an audit check if it is part of the targetCheckNames for one or more scheduled audits for the AWS account.

```
aws iot update-account-audit-configuration \
    --audit-check-configurations "{\"AUTHENTICATED_COGNITO_ROLE_OVERLY_PERMISSIVE_CHECK\":{\"enabled\":true}}"
```
This command produces no output.
For more information, see [Audit Commands](https://docs.aws.amazon.com/iot/latest/developerguide/AuditCommands.html) in the *AWS IoT Developer Guide*.
+  For API details, see [UpdateAccountAuditConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/update-account-audit-configuration.html) in *AWS CLI Command Reference*.

## update-audit-suppression

<a name="iot_UpdateAuditSuppression_cli_topic"></a>

The following code example shows how to use update-audit-suppression.

AWS CLI
To update an audit finding suppression
The following update-audit-suppression example updates an audit finding suppression's expiration date to 2020-09-21.

```
aws iot update-audit-suppression \
    --check-name {{DEVICE_CERTIFICATE_EXPIRING_CHECK}} \
    --resource-identifier {{deviceCertificateId=c7691e8b4a5f7d9e8c6b3a2f1e0d9c8b7a6f5e4d3c2b1a0f9e8d7c6b5a4f3e2d}} \
    --no-suppress-indefinitely \
    --expiration-date {{2020-09-21}}
```
This command produces no output.
For more information, see [Audit finding suppressions](https://docs.aws.amazon.com/iot/latest/developerguide/audit-finding-suppressions.html) in the *AWS IoT Developers Guide*.
+  For API details, see [UpdateAuditSuppression](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/update-audit-suppression.html) in *AWS CLI Command Reference*.

## update-authorizer

<a name="iot_UpdateAuthorizer_cli_topic"></a>

The following code example shows how to use update-authorizer.

AWS CLI
To update a custom authorizer
The following update-authorizer example he state of CustomAuthorizer2 to INACTIVE.

```
aws iot update-authorizer \
    --authorizer-name {{CustomAuthorizer2}} \
    --status {{INACTIVE}}
```
Output:

```
{
    "authorizerName": "CustomAuthorizer2",
    "authorizerArn": "arn:aws:iot:us-west-2:123456789012:authorizer/CustomAuthorizer2"
}
```
For more information, see [Creating and managing custom authorizers (CLI)](https://docs.aws.amazon.com/iot/latest/developerguide/config-custom-auth.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [UpdateAuthorizer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/update-authorizer.html) in *AWS CLI Command Reference*.
