---
title: "Tutorial: Using IAM Identity Center to run Amazon S3 commands in the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso-tutorial.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Tutorial: Using IAM Identity Center to run Amazon S3 commands in the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso-tutorial-2.md
---

# Tutorial: Using IAM Identity Center to run Amazon S3 commands in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso-tutorial.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tutorial: Using IAM Identity Center to run Amazon S3 commands in the AWS CLI.

This topic describes how to configure the AWS CLI to authenticate users with current AWS IAM Identity Center (IAM Identity Center) to retrieve credentials to run AWS Command Line Interface (AWS CLI) commands for Amazon Simple Storage Service (Amazon S3).

Topics
+ Step 1: Authentication in IAM Identity Center
+ Step 2: Gather your IAM Identity Center information
+ Step 3: Create Amazon S3 buckets
+ Step 4: Install the AWS CLI
+ Step 5: Configure your AWS CLI profile
+ Step 6: Log in to IAM Identity Center
+ Step 7: Run Amazon S3 commands
+ Step 8: Log out of IAM Identity Center
+ Step 9: Clean up resources
+ Troubleshooting
+ Additional resources

## Step 1: Authentication in IAM Identity Center

<a name="cli-configure-sso-tutorial-authentication"></a>

Gain access to SSO authentication within IAM Identity Center. Choose one of the following methods to access your AWS credentials.

## I do not have established access through IAM Identity Center

<a name="idc-access"></a>

Follow the instructions in [Getting started](https://docs.aws.amazon.com/singlesignon/latest/userguide/getting-started.html) in the *AWS IAM Identity Center User Guide*. This process activates IAM Identity Center, creates an administrative user, and adds an appropriate least-privilege permission set.

Note
Create a permission set that applies least-privilege permissions. We recommend using the predefined PowerUserAccess permission set, unless your employer has created a custom permission set for this purpose.

Exit the portal and sign in again to see your AWS accounts, programmatic access details, and options for Administrator or PowerUserAccess. Select PowerUserAccess when working with the SDK.

## I already have access to AWS through a federated identity provider managed by my employer (such as Azure AD or Okta)

<a name="federated-access"></a>

Sign in to AWS through your identity provider’s portal. If your Cloud Administrator has granted you PowerUserAccess (developer) permissions, you see the AWS accounts that you have access to and your permission set. Next to the name of your permission set, you see options to access the accounts manually or programmatically using that permission set.

Custom implementations might result in different experiences, such as different permission set names. If you're not sure which permission set to use, contact your IT team for help.

## I already have access to AWS through the AWS access portal managed by my employer

<a name="accessportal-access"></a>

Sign in to AWS through your AWS access portal. If your Cloud Administrator has granted you PowerUserAccess (developer) permissions, you see the AWS accounts that you have access to and your permission set. Next to the name of your permission set, you see options to access the accounts manually or programmatically using that permission set.

## I already have access to AWS through a federated custom identity provider managed by my employer

<a name="customfederated-access"></a>

Contact your IT team for help.
