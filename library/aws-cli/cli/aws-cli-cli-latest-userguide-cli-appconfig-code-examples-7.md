---
title: "AWS AppConfig examples using AWS CLI: get-environment"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_appconfig_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS AppConfig examples using AWS CLI: get-environment."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples-8.md
---

# AWS AppConfig examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_appconfig_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS AppConfig examples using AWS CLI: get-environment.

## get-environment

<a name="appconfig_GetEnvironment_cli_topic"></a>

The following code example shows how to use get-environment.

AWS CLI
To retrieve environment details
The following get-environment example returns the details and state of the specified environment.

```
aws appconfig get-environment \
    --application-id {{339ohji}} \
    --environment-id {{54j1r29}}
```
Output:

```
{
    "ApplicationId": "339ohji",
    "Id": "54j1r29",
    "Name": "Example-Environment",
    "State": "ReadyForDeployment"
}
```
For more information, see [Step 2: Creating an environment](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-creating-environment.html) in the *AWS AppConfig User Guide*.
+  For API details, see [GetEnvironment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/get-environment.html) in *AWS CLI Command Reference*.

## get-extension-association

<a name="appconfig_GetExtensionAssociation_cli_topic"></a>

The following code example shows how to use get-extension-association.

AWS CLI
To get extension association details
The following get-extension-association example displays information about an extension association.

```
aws appconfig get-extension-association \
    --extension-association-id {{a1b2c3d4}}
```
Output:

```
{
    "Id": "a1b2c3d4",
    "ExtensionArn": "arn:aws:appconfig:us-west-2:123456789012:extension/S3-backup-extension/1",
    "ResourceArn": "arn:aws:appconfig:us-west-2:123456789012:application/Finance",
    "Parameters": {
        "S3bucket": "FinanceConfigurationBackup"
    },
    "ExtensionVersionNumber": 1
}
```
For more information, see [Working with AWS AppConfig extensions](https://docs.aws.amazon.com/appconfig/latest/userguide/working-with-appconfig-extensions.html) in the *AWS AppConfig User Guide*.
+  For API details, see [GetExtensionAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/get-extension-association.html) in *AWS CLI Command Reference*.

## get-extension

<a name="appconfig_GetExtension_cli_topic"></a>

The following code example shows how to use get-extension.

AWS CLI
To get extension details
The following get-extension example displays information about an extension.

```
aws appconfig get-extension \
    --extension-identifier {{S3-backup-extension}}
```
Output:

```
{
    "Id": "1A2B3C4D",
    "Name": "S3-backup-extension",
    "VersionNumber": 1,
    "Arn": "arn:aws:appconfig:us-west-2:123456789012:extension/S3-backup-extension/1",
    "Actions": {
        "PRE_CREATE_HOSTED_CONFIGURATION_VERSION": [
            {
                "Name": "S3backup",
                "Uri": "arn:aws:lambda:us-west-2:123456789012:function:S3backupfunction",
                "RoleArn": "arn:aws:iam::123456789012:role/appconfigextensionrole"
            }
        ]
    },
    "Parameters": {
        "S3bucket": {
            "Required": true
        }
    }
}
```
For more information, see [Working with AWS AppConfig extensions](https://docs.aws.amazon.com/appconfig/latest/userguide/working-with-appconfig-extensions.html) in the *AWS AppConfig User Guide*.
+  For API details, see [GetExtension](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/get-extension.html) in *AWS CLI Command Reference*.
