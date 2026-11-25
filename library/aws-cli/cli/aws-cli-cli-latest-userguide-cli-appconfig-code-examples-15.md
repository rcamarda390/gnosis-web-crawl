---
title: "AWS AppConfig examples using AWS CLI: update-extension-association"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_appconfig_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS AppConfig examples using AWS CLI: update-extension-association."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples-14.md
---

# AWS AppConfig examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_appconfig_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS AppConfig examples using AWS CLI: update-extension-association.

## update-extension-association

<a name="appconfig_UpdateExtensionAssociation_cli_topic"></a>

The following code example shows how to use update-extension-association.

AWS CLI
To update an AWS AppConfig extension association
The following update-extension-association example adds a new parameter value to an extension association in AWS AppConfig.

```
aws appconfig update-extension-association \
    --extension-association-id {{a1b2c3d4}} \
    --parameters {{S3bucket=FinanceMobileApp}}
```
Output:

```
{
    "Id": "a1b2c3d4",
    "ExtensionArn": "arn:aws:appconfig:us-west-2:123456789012:extension/S3-backup-extension/1",
    "ResourceArn": "arn:aws:appconfig:us-west-2:123456789012:application/Finance",
    "Parameters": {
        "S3bucket": "FinanceMobileApp"
    },
    "ExtensionVersionNumber": 1
}
```
For more information, see [Working with AWS AppConfig extensions](https://docs.aws.amazon.com/appconfig/latest/userguide/working-with-appconfig-extensions.html) in the *AWS AppConfig User Guide*.
+  For API details, see [UpdateExtensionAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/update-extension-association.html) in *AWS CLI Command Reference*.

## update-extension

<a name="appconfig_UpdateExtension_cli_topic"></a>

The following code example shows how to use update-extension.

AWS CLI
To update an AWS AppConfig extension
The following update-extension example adds an additional parameter Key to an extension in AWS AppConfig.

```
aws appconfig update-extension \
    --extension-identifier {{S3-backup-extension}} \
    --parameters {{S3bucket={Required=true},CampaignID={Required=false}}}
```
Output:

```
{
    "Id": "1A2B3C4D",
    "Name": "S3-backup-extension",
    "VersionNumber": 1,
    "Arn": "arn:aws:appconfig:us-west-2:123456789012:extension/1A2B3C4D/1",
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
        "CampaignID": {
            "Required": false
        },
        "S3bucket": {
            "Required": true
        }
    }
}
```
For more information, see [Working with AWS AppConfig extensions](https://docs.aws.amazon.com/appconfig/latest/userguide/working-with-appconfig-extensions.html) in the *AWS AppConfig User Guide*.
+  For API details, see [UpdateExtension](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/update-extension.html) in *AWS CLI Command Reference*.

## validate-configuration

<a name="appconfig_ValidateConfiguration_cli_topic"></a>

The following code example shows how to use validate-configuration.

AWS CLI
To validate a configuration
The following validate-configuration example uses the validators in a configuration profile to validate a configuration.

```
aws appconfig validate-configuration \
    --application-id {{abc1234}} \
    --configuration-profile-id {{ur8hx2f}} \
    --configuration-version {{1}}
```
This command produces no output.
For more information, see [Step 3: Creating a configuration and a configuration profile](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-creating-configuration-and-profile.html) in the *AWS AppConfig User Guide*.
+  For API details, see [ValidateConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/validate-configuration.html) in *AWS CLI Command Reference*.
