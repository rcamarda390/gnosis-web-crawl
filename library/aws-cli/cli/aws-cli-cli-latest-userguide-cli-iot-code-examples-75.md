---
title: "AWS IoT examples using AWS CLI: update-role-alias"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: update-role-alias."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-74.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-76.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: update-role-alias.

## update-role-alias

<a name="iot_UpdateRoleAlias_cli_topic"></a>

The following code example shows how to use update-role-alias.

AWS CLI
To update a role alias
The following update-role-alias example updates the LightBulbRole role alias.

```
aws iot update-role-alias \
    --role-alias {{LightBulbRole}} \
    --role-arn {{arn:aws:iam::123456789012:role/lightbulbrole-001}}
```
Output:

```
{
    "roleAlias": "LightBulbRole",
    "roleAliasArn": "arn:aws:iot:us-west-2:123456789012:rolealias/LightBulbRole"
}
```
For more information, see [Authorizing direct calls to AWS services using AWS IoT Core credential provider](https://docs.aws.amazon.com/iot/latest/developerguide/authorizing-direct-aws.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [UpdateRoleAlias](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/update-role-alias.html) in *AWS CLI Command Reference*.

## update-scheduled-audit

<a name="iot_UpdateScheduledAudit_cli_topic"></a>

The following code example shows how to use update-scheduled-audit.

AWS CLI
To update a scheduled audit definition
The following update-scheduled-audit example changes the target check names for an AWS IoT Device Defender scheduled audit.

```
aws iot update-scheduled-audit \
    --scheduled-audit-name {{WednesdayCertCheck}} \
    --target-check-names {{CA_CERTIFICATE_EXPIRING_CHECK}} {{DEVICE_CERTIFICATE_EXPIRING_CHECK}} {{REVOKED_CA_CERTIFICATE_STILL_ACTIVE_CHECK}}
```
Output:

```
{
    "scheduledAuditArn": "arn:aws:iot:us-west-2:123456789012:scheduledaudit/WednesdayCertCheck"
}
```
For more information, see [Audit Commands](https://docs.aws.amazon.com/iot/latest/developerguide/AuditCommands.html) in the *AWS IoT Developer Guide*.
+  For API details, see [UpdateScheduledAudit](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/update-scheduled-audit.html) in *AWS CLI Command Reference*.

## update-security-profile

<a name="iot_UpdateSecurityProfile_cli_topic"></a>

The following code example shows how to use update-security-profile.

AWS CLI
To change a security profile
The following update-security-profile example updates both the description and the behaviors for an AWS IoT Device Defender security profile.

```
aws iot update-security-profile \
    --security-profile-name {{PossibleIssue}} \
    --security-profile-description {{"Check to see if authorization fails 12 times in 5 minutes or if cellular bandwidth exceeds 128"}}  \
    --behaviors "[{\"name\":\"CellularBandwidth\",\"metric\":\"aws:message-byte-size\",\"criteria\":{\"comparisonOperator\":\"greater-than\",\"value\":{\"count\":128},\"consecutiveDatapointsToAlarm\":1,\"consecutiveDatapointsToClear\":1}},{\"name\":\"Authorization\",\"metric\":\"aws:num-authorization-failures\",\"criteria\":{\"comparisonOperator\":\"less-than\",\"value\":{\"count\":12},\"durationSeconds\":300,\"consecutiveDatapointsToAlarm\":1,\"consecutiveDatapointsToClear\":1}}]"
```
Output:
