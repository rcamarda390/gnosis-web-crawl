---
title: "AWS IoT examples using AWS CLI: delete-registration-code"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: delete-registration-code."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-21.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-23.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: delete-registration-code.

## delete-registration-code

<a name="iot_DeleteRegistrationCode_cli_topic"></a>

The following code example shows how to use delete-registration-code.

AWS CLI
To delete your registration cod
The following delete-registration-code example deletes an AWS IoT account-specific registration code.

```
aws iot delete-registration-code
```
This command produces no output.
For more information, see [Use Your Own Certificate](https://docs.aws.amazon.com/iot/latest/developerguide/device-certs-your-own.html) in the *AWS IoT Developer Guide*.
+  For API details, see [DeleteRegistrationCode](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-registration-code.html) in *AWS CLI Command Reference*.

## delete-role-alias

<a name="iot_DeleteRoleAlias_cli_topic"></a>

The following code example shows how to use delete-role-alias.

AWS CLI
To delete an AWS IoT role alias
The following delete-role-alias example deletes an AWS IoT role alias named LightBulbRole.

```
aws iot delete-role-alias \
    --role-alias {{LightBulbRole}}
```
This command produces no output.
For more information, see [Authorizing Direct Calls to AWS Services](https://docs.aws.amazon.com/iot/latest/developerguide/authorizing-direct-aws.html) in the *AWS IoT Developer Guide*.
+  For API details, see [DeleteRoleAlias](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-role-alias.html) in *AWS CLI Command Reference*.

## delete-scheduled-audit

<a name="iot_DeleteScheduledAudit_cli_topic"></a>

The following code example shows how to use delete-scheduled-audit.

AWS CLI
To delete a scheduled audit
The following delete-scheduled-audit example deletes the AWS IoT Device Defender scheduled audit named AWSIoTDeviceDefenderDailyAudit.

```
aws iot delete-scheduled-audit \
    --scheduled-audit-name {{AWSIoTDeviceDefenderDailyAudit}}
```
This command produces no output.
For more information, see [Audit Commands](https://docs.aws.amazon.com/iot/latest/developerguide/AuditCommands.html) in the *AWS IoT Developer Guide*.
+  For API details, see [DeleteScheduledAudit](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-scheduled-audit.html) in *AWS CLI Command Reference*.

## delete-security-profile

<a name="iot_DeleteSecurityProfile_cli_topic"></a>

The following code example shows how to use delete-security-profile.

AWS CLI
To delete a security profile
The following delete-security-profile example deletes a security profile named PossibleIssue.

```
aws iot delete-security-profile \
    --security-profile-name {{PossibleIssue}}
```
This command produces no output.
For more information, see [Detect Commands](https://docs.aws.amazon.com/iot/latest/developerguide/DetectCommands.html) in the *AWS IoT Developer Guide*.
+  For API details, see [DeleteSecurityProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-security-profile.html) in *AWS CLI Command Reference*.

## delete-stream

<a name="iot_DeleteStream_cli_topic"></a>

The following code example shows how to use delete-stream.

AWS CLI
To delete a stream
The following delete-stream example deletes the specified stream.

```
aws iot delete-stream \
    --stream-id {{stream12345}}
```
This command produces no output.
For more information, see [MQTT-based file delivery](https://docs.aws.amazon.com/iot/latest/developerguide/mqtt-based-file-delivery.html) in the *AWS IoT Developer Guide*.
+  For API details, see [DeleteStream](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-stream.html) in *AWS CLI Command Reference*.
