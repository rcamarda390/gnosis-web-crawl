---
title: "AWS AppConfig examples using AWS CLI: get-hosted-configuration-version"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_appconfig_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS AppConfig examples using AWS CLI: get-hosted-configuration-version."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples-9.md
---

# AWS AppConfig examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_appconfig_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS AppConfig examples using AWS CLI: get-hosted-configuration-version.

## get-hosted-configuration-version

<a name="appconfig_GetHostedConfigurationVersion_cli_topic"></a>

The following code example shows how to use get-hosted-configuration-version.

AWS CLI
To retrieve hosted configuration details
The following get-hosted-configuration-version example retrieves the configuration details of the AWS AppConfig hosted configuration.

```
aws appconfig get-hosted-configuration-version {{hosted-configuration-version-output}} \
    --application-id {{339ohji}} \
    --configuration-profile-id {{ur8hx2f}} \
    --version-number {{1}}
```
Contents of hosted-configuration-version-output:

```
{ "Name": "ExampleApplication", "Id": ExampleID, "Rank": 7 }
```
Output:

```
{
    "ApplicationId": "339ohji",
    "ConfigurationProfileId": "ur8hx2f",
    "VersionNumber": 1,
    "ContentType": "application/json"
}
```
For more information, see [About the AWS AppConfig hosted configuration store](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-creating-configuration-and-profile-about-hosted-store.html) in the *AWS AppConfig User Guide*.
+  For API details, see [GetHostedConfigurationVersion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/get-hosted-configuration-version.html) in *AWS CLI Command Reference*.

## list-applications

<a name="appconfig_ListApplications_cli_topic"></a>

The following code example shows how to use list-applications.

AWS CLI
To list the available applications
The following list-applications example lists the available applications in your AWS account.

```
aws appconfig list-applications
```
Output:

```
{
    "Items": [
        {
            "Id": "339ohji",
            "Name": "test-application",
            "Description": "An application used for creating an example."
        },
        {
            "Id": "rwalwu7",
            "Name": "Test-Application"
        }
    ]
}
```
For more information, see [Creating a namespace for your application in AWS AppConfig](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-creating-namespace.html) in the *AWS AppConfig User Guide*.
+  For API details, see [ListApplications](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/list-applications.html) in *AWS CLI Command Reference*.

## list-configuration-profiles

<a name="appconfig_ListConfigurationProfiles_cli_topic"></a>

The following code example shows how to use list-configuration-profiles.

AWS CLI
To list the available configuration profiles
The following list-configuration-profiles example lists the available configuration profiles for the specified application.

```
aws appconfig list-configuration-profiles \
    --application-id {{339ohji}}
```
Output:

```
{
    "Items": [
        {
            "ApplicationId": "339ohji",
            "Id": "ur8hx2f",
            "Name": "Example-Configuration-Profile",
            "LocationUri": "ssm-parameter://Example-Parameter"
        }
    ]
}
```
For more information, see [Step 3: Creating a configuration and a configuration profile](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-creating-configuration-and-profile.html) in the *AWS AppConfig User Guide*.
+  For API details, see [ListConfigurationProfiles](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/list-configuration-profiles.html) in *AWS CLI Command Reference*.

## list-deployment-strategies

<a name="appconfig_ListDeploymentStrategies_cli_topic"></a>

The following code example shows how to use list-deployment-strategies.

AWS CLI
To list the available deployment strategies
The following list-deployment-strategies example lists the available deployment strategies in your AWS account.

```
aws appconfig list-deployment-strategies
```
Output:
