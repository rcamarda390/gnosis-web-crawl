---
title: "Tutorial: Using IAM Identity Center to run Amazon S3 commands in the AWS CLI: Step 2: Gather your IAM Identity Center in"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso-tutorial.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Tutorial: Using IAM Identity Center to run Amazon S3 commands in the AWS CLI: Step 2: Gather your IAM Identity Center in."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso-tutorial.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso-tutorial-3.md
---

# Tutorial: Using IAM Identity Center to run Amazon S3 commands in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso-tutorial.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tutorial: Using IAM Identity Center to run Amazon S3 commands in the AWS CLI: Step 2: Gather your IAM Identity Center in.

## Step 2: Gather your IAM Identity Center information

<a name="cli-configure-sso-tutorial-gather"></a>

After gaining access to AWS, gather your IAM Identity Center information by performing the following:

1. Gather your SSO Start URL and SSO Region values that you need to run aws configure sso

   1. In your AWS access portal, select the permission set you use for development, and select the Access keys link.

   1. In the Get credentials dialog box, choose the tab that matches your operating system.

   1. Choose the IAM Identity Center credentials method to get the SSO Start URL and SSO Region values.

1. Alternatively, starting with version 2.22.0, you can use the new Issuer URL instead of the Start URL. The Issuer URL is located in the AWS IAM Identity Center console in one of the following locations:
   + On the Dashboard page, the Issuer URL is in the settings summary.
   + On the Settings page, the Issuer URL is in the Identity source settings.

1. For information on which scopes value to register, see [OAuth 2.0 Access scopes](https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps-saml2-oauth2.html#oidc-concept) in the *IAM Identity Center User Guide*.

## Step 3: Create Amazon S3 buckets

<a name="cli-configure-sso-tutorial-buckets"></a>

Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

For this tutorial, create a few buckets to be later retrieved in a list.

## Step 4: Install the AWS CLI

<a name="cli-configure-sso-tutorial-install"></a>

Install the AWS CLI following the instructions for your operating system. For more information, see [Installing or updating to the latest version of the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install.md).

Once installed, you can verify the installation by opening your preferred terminal and running the following command. This should display your installed version of the AWS CLI.

```
$ aws --version
```

## Step 5: Configure your AWS CLI profile

<a name="cli-configure-sso-tutorial-configure"></a>

Configure your profile using one of the following methods

## Configure your profile with the aws configure sso wizard

<a name="li-configure-sso-tutorial-configure-wizard"></a>

The sso-session section of the config file is used to group configuration variables for acquiring SSO access tokens, which can then be used to acquire AWS credentials. The following settings are used:
+ (Required) sso\_start\_url
+ (Required unless using a vanity URL that resolves to a region-carrying endpoint) sso\_region
+ sso\_account\_id
+ sso\_role\_name
+ sso\_registration\_scopes

You define an sso-session section and associate it to a profile. The sso_region and sso_start_url settings must be set within the sso-session section. Typically, sso_account_id and sso_role_name must be set in the profile section so that the SDK can request SSO credentials.

The following example configures the SDK to request SSO credentials and supports automated token refresh:

```
$ aws configure sso
SSO session name (Recommended): {{my-sso}}
SSO start URL [None]: {{https://my-sso-portal.awsapps.com/start}}
SSO region [None]: {{us-east-1}}
SSO registration scopes [None]: {{sso:account:access}}
```

For dual-stack support, you can use the dual-stack SSO start URL format:

```
$ aws configure sso
SSO session name (Recommended): {{my-sso}}
SSO start URL [None]: {{https://ssoins-1234567890abcdef.portal.us-east-1.app.aws}}
SSO region [None]: {{us-east-1}}
SSO registration scopes [None]: {{sso:account:access}}
```

The following example shows how to configure SSO with a vanity URL. If your organization provides a vanity URL (for example, https://aws.mycompany.com) that redirects to your IAM Identity Center access portal, you can enter it as the SSO start URL. The AWS CLI automatically resolves the redirect and derives the Region, so the sso_region prompt is skipped:

```
$ aws configure sso
SSO session name (Recommended): {{my-sso}}
SSO start URL [None]: {{https://aws.mycompany.com}}
SSO registration scopes [None]: {{sso:account:access}}
```
