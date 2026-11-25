---
title: "AWS AppConfig examples using AWS CLI: create-extension-association"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_appconfig_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS AppConfig examples using AWS CLI: create-extension-association."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples-3.md
---

# AWS AppConfig examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_appconfig_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS AppConfig examples using AWS CLI: create-extension-association.

## create-extension-association

<a name="appconfig_CreateExtensionAssociation_cli_topic"></a>

The following code example shows how to use create-extension-association.

AWS CLI
To create an extension association
The following create-extension-association example creates a new extension association in AWS AppConfig.

```
aws appconfig create-extension-association \
    --extension-identifier {{S3-backup-extension}} \
    --resource-identifier {{"arn:aws:appconfig:us-west-2:123456789012:application/Finance"}} \
    --parameters {{S3bucket=FinanceConfigurationBackup}}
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
+  For API details, see [CreateExtensionAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/create-extension-association.html) in *AWS CLI Command Reference*.

## create-extension

<a name="appconfig_CreateExtension_cli_topic"></a>

The following code example shows how to use create-extension.

AWS CLI
To create an extension
The following create-extension example creates a new extension in AWS AppConfig.

```
aws appconfig create-extension \
    --name {{S3-backup-extension}} \
    --actions {{PRE_CREATE_HOSTED_CONFIGURATION_VERSION=[{Name=S3backup,Uri=arn:aws:lambda:us-west-2:123456789012:function:s3backupfunction,RoleArn=arn:aws:iam::123456789012:role/appconfigextensionrole}]}} \
    --parameters {{S3bucket={Required=true}}}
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
                "Uri": "arn:aws:lambda:us-west-2:123456789012:function:s3backupfunction",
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
+  For API details, see [CreateExtension](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/create-extension.html) in *AWS CLI Command Reference*.
