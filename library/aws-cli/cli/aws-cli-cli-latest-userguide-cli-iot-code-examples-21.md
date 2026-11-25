---
title: "AWS IoT examples using AWS CLI: delete-ota-update"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: delete-ota-update."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-20.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-22.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: delete-ota-update.

## delete-ota-update

<a name="iot_DeleteOtaUpdate_cli_topic"></a>

The following code example shows how to use delete-ota-update.

AWS CLI
To delete an OTA update
The following delete-ota-update example deletes the specified OTA update.

```
aws iot delete-ota-update \
    --ota-update-id {{ota12345}} \
    --delete-stream \
    --force-delete-aws-job
```
This command produces no output.
For more information, see [Creating an OTA update with the AWS CLI](https://docs.aws.amazon.com/freertos/latest/userguide/ota-cli-workflow.html) in the *FreeRTOS User Guide*.
+  For API details, see [DeleteOtaUpdate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-ota-update.html) in *AWS CLI Command Reference*.

## delete-policy-version

<a name="iot_DeletePolicyVersion_cli_topic"></a>

The following code example shows how to use delete-policy-version.

AWS CLI
To delete a version of policy
The following delete-policy-version example deletes version 2 of the specified policy from your AWS account.

```
aws iot delete-policy-version \
    --policy-name {{UpdateDeviceCertPolicy}} \
    --policy-version-id {{2}}
```
This command produces no output.
For more information, see [AWS IoT Policies](https://docs.aws.amazon.com/iot/latest/developerguide/iot-policies.html) in the *AWS IoT Developer Guide*.
+  For API details, see [DeletePolicyVersion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-policy-version.html) in *AWS CLI Command Reference*.

## delete-policy

<a name="iot_DeletePolicy_cli_topic"></a>

The following code example shows how to use delete-policy.

AWS CLI
To delete a policy
The following delete-policy example deletes the specified policy from your AWS account.

```
aws iot delete-policy \
    --policy-name {{UpdateDeviceCertPolicy}}
```
This command produces no output.
For more information, see [AWS IoT Policies](https://docs.aws.amazon.com/iot/latest/developerguide/iot-policies.html) in the *AWS IoT Developers Guide*.
+  For API details, see [DeletePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-policy.html) in *AWS CLI Command Reference*.

## delete-provisioning-template-version

<a name="iot_DeleteProvisioningTemplateVersion_cli_topic"></a>

The following code example shows how to use delete-provisioning-template-version.

AWS CLI
To delete a provisioning template version
The following delete-provisioning-template-version example deletes version 2 of the specified provisioning template.

```
aws iot delete-provisioning-template-version \
    --version-id {{2}} \
    --template-name {{"widget-template"}}
```
This command produces no output.
For more information, see [AWS IoT Secure Tunneling](https://docs.aws.amazon.com/iot/latest/developerguide/secure-tunneling.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [DeleteProvisioningTemplateVersion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-provisioning-template-version.html) in *AWS CLI Command Reference*.

## delete-provisioning-template

<a name="iot_DeleteProvisioningTemplate_cli_topic"></a>

The following code example shows how to use delete-provisioning-template.

AWS CLI
To delete a provisioning template
The following delete-provisioning-template example deletes the specified provisioning template.

```
aws iot delete-provisioning-template \
    --template-name {{widget-template}}
```
This command produces no output.
For more information, see [AWS IoT Secure Tunneling](https://docs.aws.amazon.com/iot/latest/developerguide/secure-tunneling.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [DeleteProvisioningTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-provisioning-template.html) in *AWS CLI Command Reference*.
