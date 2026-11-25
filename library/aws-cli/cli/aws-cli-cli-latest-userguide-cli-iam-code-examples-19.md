---
title: "IAM examples using AWS CLI: enable-mfa-device"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: enable-mfa-device."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-18.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-20.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: enable-mfa-device.

## enable-mfa-device

<a name="iam_EnableMfaDevice_cli_topic"></a>

The following code example shows how to use enable-mfa-device.

AWS CLI
To enable an MFA device
The following enable-mfa-device example assigns the MFA device with the serial number arn:aws:iam::123456789012:mfa/BobsMFADevice to the user Bob. The command also synchronizes the device with AWS by including the first two codes in sequence from the virtual MFA device. Before you assign a virtual MFA device to a user, you create it by using the create-virtual-mfa-device command.

```
aws iam enable-mfa-device \
    --user-name {{Bob}} \
    --serial-number {{arn:aws:iam::123456789012:mfa/BobsMFADevice}} \
    --authentication-code1 {{123456}} \
    --authentication-code2 {{789012}}
```
This command produces no output.
For more information, see [Enabling a virtual multi-factor authentication (MFA) device](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_enable_virtual.html) in the *AWS IAM User Guide*.
+  For API details, see [EnableMfaDevice](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/enable-mfa-device.html) in *AWS CLI Command Reference*.

## enable-organizations-root-credentials-management

<a name="iam_EnableOrganizationsRootCredentialsManagement_cli_topic"></a>

The following code example shows how to use enable-organizations-root-credentials-management.

AWS CLI
To enable the RootCredentialsManagement feature in your organization
The following enable-organizations-root-credentials-management example enables the management of privileged root user credentials across member accounts in your organization.

```
aws iam enable-organizations-root-credentials-management
```
Output:

```
{
    "EnabledFeatures": [
        "RootCredentialsManagement"
    ],
    "OrganizationId": "o-aa111bb222"
}
```
For more information, see [Centralize root access for member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-enable-root-access.html) in the *AWS IAM User Guide*.
+  For API details, see [EnableOrganizationsRootCredentialsManagement](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/enable-organizations-root-credentials-management.html) in *AWS CLI Command Reference*.

## enable-organizations-root-sessions

<a name="iam_EnableOrganizationsRootSessions_cli_topic"></a>

The following code example shows how to use enable-organizations-root-sessions.

AWS CLI
To enable the RootSessions feature in your organization
The following enable-organizations-root-sessions example allows the management account or delegated administrator to perform privileged tasks on member accounts in your organization.

```
aws iam enable-organizations-root-sessions
```
Output:

```
{
    "EnabledFeatures": [
        "RootSessions"
    ],
    "OrganizationId": "o-aa111bb222"
}
```
For more information, see [Centralize root access for member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-enable-root-access.html) in the *AWS IAM User Guide*.
+  For API details, see [EnableOrganizationsRootSessions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/enable-organizations-root-sessions.html) in *AWS CLI Command Reference*.

## generate-credential-report

<a name="iam_GenerateCredentialReport_cli_topic"></a>

The following code example shows how to use generate-credential-report.

AWS CLI
To generate a credential report
The following generate-credential-report example attempts to generate a credential report for the AWS account.

```
aws iam generate-credential-report
```
Output:

```
{
    "State":  "STARTED",
    "Description": "No report exists. Starting a new report generation task"
}
```
For more information, see [Getting credential reports for your AWS account](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_getting-report.html) in the *AWS IAM User Guide*.
+  For API details, see [GenerateCredentialReport](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/generate-credential-report.html) in *AWS CLI Command Reference*.
