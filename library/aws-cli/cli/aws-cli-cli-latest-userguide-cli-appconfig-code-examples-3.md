---
title: "AWS AppConfig examples using AWS CLI: create-hosted-configuration-version"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_appconfig_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS AppConfig examples using AWS CLI: create-hosted-configuration-version."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples-4.md
---

# AWS AppConfig examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_appconfig_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS AppConfig examples using AWS CLI: create-hosted-configuration-version.

## create-hosted-configuration-version

<a name="appconfig_CreateHostedConfigurationVersion_cli_topic"></a>

The following code example shows how to use create-hosted-configuration-version.

AWS CLI
To create a hosted configuration version
The following create-hosted-configuration-version example creates a new configuration in the AWS AppConfig hosted configuration store. The configuration content must first be converted to base64.

```
aws appconfig create-hosted-configuration-version {{configuration_version_output_file}} \
    --application-id {{"339ohji"}} \
    --configuration-profile-id {{"ur8hx2f"}} \
    --content {{eyAiTmFtZSI6ICJFeGFtcGxlQXBwbGljYXRpb24iLCAiSWQiOiBFeGFtcGxlSUQsICJSYW5rIjogNyB9}} \
    --content-type {{"application/json"}}
```
Contents of configuration_version_output_file:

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
For more information, see [About the AWS AppConfig hosted configuration store](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-creating-configuration-and-profile-about-hosted-store.html) in the *AWS Appconfig User Guide*.
+  For API details, see [CreateHostedConfigurationVersion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/create-hosted-configuration-version.html) in *AWS CLI Command Reference*.

## delete-application

<a name="appconfig_DeleteApplication_cli_topic"></a>

The following code example shows how to use delete-application.

AWS CLI
To delete an application
The following delete-application example deletes the specified application.

```
aws appconfig delete-application \
    --application-id {{339ohji}}
```
This command produces no output.
For more information, see [Creating a namespace for your application in AWS AppConfig](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-creating-namespace.html) in the *AWS AppConfig User Guide*.
+  For API details, see [DeleteApplication](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/delete-application.html) in *AWS CLI Command Reference*.

## delete-configuration-profile

<a name="appconfig_DeleteConfigurationProfile_cli_topic"></a>

The following code example shows how to use delete-configuration-profile.

AWS CLI
To delete a configuration profile
The following delete-configuration-profile example deletes the specified configuration profile.

```
aws appconfig delete-configuration-profile \
    --application-id {{339ohji}} \
    --configuration-profile-id {{ur8hx2f}}
```
This command produces no output.
For more information, see [Step 3: Creating a configuration and a configuration profile](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-creating-configuration-and-profile.html) in the *AWS AppConfig User Guide*.
+  For API details, see [DeleteConfigurationProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/delete-configuration-profile.html) in *AWS CLI Command Reference*.

## delete-deployment-strategy

<a name="appconfig_DeleteDeploymentStrategy_cli_topic"></a>

The following code example shows how to use delete-deployment-strategy.

AWS CLI
To delete a deployment strategy
The following delete-deployment-strategy example deletes the specified deployment strategy.

```
aws appconfig delete-deployment-strategy \
    --deployment-strategy-id {{1225qzk}}
```
This command produces no output.
For more information, see [Step 4: Creating a deployment strategy](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-creating-deployment-strategy.html) in the *AWS AppConfig User Guide*.
+  For API details, see [DeleteDeploymentStrategy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/delete-deployment-strategy.html) in *AWS CLI Command Reference*.
