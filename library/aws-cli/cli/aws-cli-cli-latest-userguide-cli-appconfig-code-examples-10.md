---
title: "AWS AppConfig examples using AWS CLI: list-extension-associations"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_appconfig_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS AppConfig examples using AWS CLI: list-extension-associations."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples-11.md
---

# AWS AppConfig examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_appconfig_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS AppConfig examples using AWS CLI: list-extension-associations.

## list-extension-associations

<a name="appconfig_ListExtensionAssociations_cli_topic"></a>

The following code example shows how to use list-extension-associations.

AWS CLI
To list all AWS AppConfig extension associations in your AWS account for an AWS Region
The following list-extension-associations example lists all AWS AppConfig extension associations for the current AWS account in the current AWS Region.

```
aws appconfig list-extension-associations
```
Output:

```
{
    "Items": [
        {
            "Id": "a1b2c3d4",
            "ExtensionArn": "arn:aws:appconfig:us-west-2:123456789012:extension/S3-backup-extension/1",
            "ResourceArn": "arn:aws:appconfig:us-west-2:123456789012:application/Finance"
        }
    ]
}
```
For more information, see [Working with AWS AppConfig extensions](https://docs.aws.amazon.com/appconfig/latest/userguide/working-with-appconfig-extensions.html) in the *AWS AppConfig User Guide*.
+  For API details, see [ListExtensionAssociations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/list-extension-associations.html) in *AWS CLI Command Reference*.

## list-extensions

<a name="appconfig_ListExtensions_cli_topic"></a>

The following code example shows how to use list-extensions.

AWS CLI
To list all AWS AppConfig extensions in your AWS account for an AWS Region
The following list-extensions example lists all AWS AppConfig extensions for the current AWS account in the current AWS Region. The command returns custom and AWS authored extensions.

```
aws appconfig list-extensions
```
Output:
