---
title: "Security Hub CSPM examples using AWS CLI: enable-import-findings-for-product"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Security Hub CSPM examples using AWS CLI: enable-import-findings-for-product."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-17.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-19.md
---

# Security Hub CSPM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Hub CSPM examples using AWS CLI: enable-import-findings-for-product.

## enable-import-findings-for-product

<a name="securityhub_EnableImportFindingsForProduct_cli_topic"></a>

The following code example shows how to use enable-import-findings-for-product.

AWS CLI
To start receiving findings from a product integration
The following enable-import-findings-for-product example enables the flow of findings from the specified product integration.

```
aws securityhub enable-import-findings-for-product \
    --product-arn {{"arn:aws:securityhub:us-west-2:123456789333:product/crowdstrike/crowdstrike-falcon"}}
```
Output:

```
{
    "ProductSubscriptionArn": "arn:aws:securityhub:us-west-2:123456789012:product-subscription/crowdstrike/crowdstrike-falcon"
}
```
For more information, see [Managing product integrations](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-integrations-managing.html) in the *AWS Security Hub User Guide*.
+  For API details, see [EnableImportFindingsForProduct](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/enable-import-findings-for-product.html) in *AWS CLI Command Reference*.

## enable-organization-admin-account

<a name="securityhub_EnableOrganizationAdminAccount_cli_topic"></a>

The following code example shows how to use enable-organization-admin-account.

AWS CLI
To designate an organization account as a Security Hub administrator account
The following enable-organization-admin-account example designates the specified account as a Security Hub administrator account.

```
aws securityhub enable-organization-admin-account \
    --admin-account-id {{123456789012}}
```
This command produces no output.
For more information, see [Designating a Security Hub administrator account](https://docs.aws.amazon.com/securityhub/latest/userguide/designate-orgs-admin-account.html) in the *AWS Security Hub User Guide*.
+  For API details, see [EnableOrganizationAdminAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/enable-organization-admin-account.html) in *AWS CLI Command Reference*.

## enable-security-hub

<a name="securityhub_EnableSecurityHub_cli_topic"></a>

The following code example shows how to use enable-security-hub.

AWS CLI
To enable AWS Security Hub
The following enable-security-hub example enables AWS Security Hub for the requesting account. It configures Security Hub to enable the default standards. For the hub resource, it assigns the value Security to the tag Department.

```
aws securityhub enable-security-hub \
    --enable-default-standards \
    --tags '{{{"Department": "Security"}}}'
```
This command produces no output.
For more information, see [Enabling Security Hub](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-settingup.html) in the *AWS Security Hub User Guide*.
+  For API details, see [EnableSecurityHub](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/enable-security-hub.html) in *AWS CLI Command Reference*.

## get-administrator-account

<a name="securityhub_GetAdministratorAccount_cli_topic"></a>

The following code example shows how to use get-administrator-account.

AWS CLI
To retrieve information about an administrator account
The following get-administrator-account example retrieves information about the administrator account for the requesting account.

```
aws securityhub get-administrator-account
```
Output:

```
{
    "Administrator": {
        "AccountId": "123456789012",
        "InvitationId": "7ab938c5d52d7904ad09f9e7c20cc4eb",
        "InvitedAt": "2020-06-01T20:21:18.042000+00:00",
        "MemberStatus": "ASSOCIATED"
    }
}
```
For more information, see [Managing administrator and member accounts](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-accounts.html) in the *AWS Security Hub User Guide*.
+  For API details, see [GetAdministratorAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/get-administrator-account.html) in *AWS CLI Command Reference*.
