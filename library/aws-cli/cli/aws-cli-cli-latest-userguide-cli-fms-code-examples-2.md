---
title: "Firewall Manager examples using AWS CLI: get-admin-account"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_fms_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Firewall Manager examples using AWS CLI: get-admin-account."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-fms-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-fms-code-examples-3.md
---

# Firewall Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_fms_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Firewall Manager examples using AWS CLI: get-admin-account.

## get-admin-account

<a name="fms_GetAdminAccount_cli_topic"></a>

The following code example shows how to use get-admin-account.

AWS CLI
To retrieve the Firewall Manager administrator account
The following get-admin-account example retrieves the administrator account.

```
aws fms get-admin-account
```
Output:

```
{
    "AdminAccount": "123456789012",
    "RoleStatus": "READY"
}
```
For more information, see [AWS Firewall Manager Prerequisites](https://docs.aws.amazon.com/waf/latest/developerguide/fms-prereq.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [GetAdminAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/fms/get-admin-account.html) in *AWS CLI Command Reference*.

## get-compliance-detail

<a name="fms_GetComplianceDetail_cli_topic"></a>

The following code example shows how to use get-compliance-detail.

AWS CLI
To retrieve the compliance information for an account
The following get-compliance-detail example retrieves compliance information for the specified policy and member account.

```
aws fms get-compliance-detail \
    --policy-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --member-account {{123456789012}}
```
Output:

```
{
    "PolicyComplianceDetail": {
        "EvaluationLimitExceeded": false,
        "IssueInfoMap": {},
        "MemberAccount": "123456789012",
        "PolicyId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "PolicyOwner": "123456789012",
        "Violators": []
    }
}
```
For more information, see [Viewing Resource Compliance with a Policy](https://docs.aws.amazon.com/waf/latest/developerguide/fms-compliance.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [GetComplianceDetail](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/fms/get-compliance-detail.html) in *AWS CLI Command Reference*.

## get-notification-channel

<a name="fms_GetNotificationChannel_cli_topic"></a>

The following code example shows how to use get-notification-channel.

AWS CLI
To retrieve the SNS topic information for Firewall Manager logs
The following get-notification-channel example retrieves the SNS topic information.

```
aws fms get-notification-channel
```
Output:

```
{
    "SnsTopicArn": "arn:aws:sns:us-west-2:123456789012:us-west-2-fms",
    "SnsRoleName": "arn:aws:iam::123456789012:role/aws-service-role/fms.amazonaws.com/AWSServiceRoleForFMS"
}
```
For more information, see [Configure Amazon SNS Notifications and Amazon CloudWatch Alarms](https://docs.aws.amazon.com/waf/latest/developerguide/get-started-fms-shield-cloudwatch.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [GetNotificationChannel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/fms/get-notification-channel.html) in *AWS CLI Command Reference*.
