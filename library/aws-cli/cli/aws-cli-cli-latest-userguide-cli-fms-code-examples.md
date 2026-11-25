---
title: "Firewall Manager examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_fms_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Firewall Manager examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-fms-code-examples-2.md
---

# Firewall Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_fms_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Firewall Manager examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Firewall Manager.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## associate-admin-account

<a name="fms_AssociateAdminAccount_cli_topic"></a>

The following code example shows how to use associate-admin-account.

AWS CLI
To set the Firewall Manager administrator account
The following associate-admin-account example sets the administrator account for Firewall Manager.

```
aws fms associate-admin-account \
    --admin-account {{123456789012}}
```
This command produces no output.
For more information, see [Set the AWS Firewall Manager Administrator Account](https://docs.aws.amazon.com/waf/latest/developerguide/enable-integration.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [AssociateAdminAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/fms/associate-admin-account.html) in *AWS CLI Command Reference*.

## delete-notification-channel

<a name="fms_DeleteNotificationChannel_cli_topic"></a>

The following code example shows how to use delete-notification-channel.

AWS CLI
To remove the SNS topic information for Firewall Manager logs
The following delete-notification-channel example removes the SNS topic information.

```
aws fms delete-notification-channel
```
This command produces no output.
For more information, see [Configure Amazon SNS Notifications and Amazon CloudWatch Alarms](https://docs.aws.amazon.com/waf/latest/developerguide/get-started-fms-shield-cloudwatch.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [DeleteNotificationChannel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/fms/delete-notification-channel.html) in *AWS CLI Command Reference*.

## delete-policy

<a name="fms_DeletePolicy_cli_topic"></a>

The following code example shows how to use delete-policy.

AWS CLI
To delete a Firewall Manager policy
The following delete-policy example removes the policy with the specified ID, along with all of its resources.

```
aws fms delete-policy \
    --policy-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --delete-all-policy-resources
```
This command produces no output.
For more information, see [Working with AWS Firewall Manager Policies](https://docs.aws.amazon.com/waf/latest/developerguide/working-with-policies.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [DeletePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/fms/delete-policy.html) in *AWS CLI Command Reference*.

## disassociate-admin-account

<a name="fms_DisassociateAdminAccount_cli_topic"></a>

The following code example shows how to use disassociate-admin-account.

AWS CLI
To remove the Firewall Manager administrator account
The following disassociate-admin-account example removes the current administrator account association from Firewall Manager.

```
aws fms disassociate-admin-account
```
This command produces no output.
For more information, see [Set the AWS Firewall Manager Administrator Account](https://docs.aws.amazon.com/waf/latest/developerguide/enable-integration.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [DisassociateAdminAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/fms/disassociate-admin-account.html) in *AWS CLI Command Reference*.
