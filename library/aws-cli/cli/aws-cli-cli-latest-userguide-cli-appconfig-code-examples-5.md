---
title: "AWS AppConfig examples using AWS CLI: get-application"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_appconfig_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS AppConfig examples using AWS CLI: get-application."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples-6.md
---

# AWS AppConfig examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_appconfig_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS AppConfig examples using AWS CLI: get-application.

## get-application

<a name="appconfig_GetApplication_cli_topic"></a>

The following code example shows how to use get-application.

AWS CLI
To list details of an application
The following get-application example lists the details of the specified application.

```
aws appconfig get-application \
    --application-id {{339ohji}}
```
Output:

```
{
    "Description": "An application used for creating an example.",
    "Id": "339ohji",
    "Name": "example-application"
}
```
For more information, see [How AWS AppConfig works](https://docs.aws.amazon.com/appconfig/latest/userguide/what-is-appconfig.html) in the *AWS AppConfig User Guide*.
+  For API details, see [GetApplication](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/get-application.html) in *AWS CLI Command Reference*.

## get-configuration-profile

<a name="appconfig_GetConfigurationProfile_cli_topic"></a>

The following code example shows how to use get-configuration-profile.

AWS CLI
To retrieve configuration profile details
The following get-configuration-profile example returns the details of the specified configuration profile.

```
aws appconfig get-configuration-profile \
    --application-id {{339ohji}} \
    --configuration-profile-id {{ur8hx2f}}
```
Output:

```
{
    "ApplicationId": "339ohji",
    "Id": "ur8hx2f",
    "Name": "Example-Configuration-Profile",
    "LocationUri": "ssm-parameter://Example-Parameter",
    "RetrievalRoleArn": "arn:aws:iam::123456789012:role/Example-App-Config-Role"
}
```
For more information, see [Step 3: Creating a configuration and a configuration profile](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-creating-configuration-and-profile.html) in the *AWS AppConfig User Guide*.
+  For API details, see [GetConfigurationProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/get-configuration-profile.html) in *AWS CLI Command Reference*.

## get-configuration

<a name="appconfig_GetConfiguration_cli_topic"></a>

The following code example shows how to use get-configuration.

AWS CLI
To retrieve configuration details
The following get-configuration example returns the configuration details of the example application. On subsequent calls to get-configuration use the client-configuration-version parameter to only update the configuration of your application if the version has changed. Only updating the configuration when the version has changed avoids excess charges incurred by calling get-configuration.

```
aws appconfig get-configuration {{configuration-output-file}} \
    --application {{"example-application"}} \
    --environment {{"Example-Environment"}} \
    --configuration {{"Example-Configuration-Profile"}} \
    --client-id {{"test-id"}}
```
Contents of configuration-output-file:

```
{ "Name": "ExampleApplication", "Id": ExampleID, "Rank": 7 }
```
Output:

```
{
    "ConfigurationVersion": "1",
    "ContentType": "application/json"
}
```
For more information, see [Retrieving feature flags and configuration data in AWS AppConfig](https://docs.aws.amazon.com/appconfig/latest/userguide/retrieving-feature-flags.html) in the *AWS AppConfig User Guide*.
+  For API details, see [GetConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/get-configuration.html) in *AWS CLI Command Reference*.
