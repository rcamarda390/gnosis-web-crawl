---
title: "AWS AppConfig examples using AWS CLI: delete-environment"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_appconfig_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS AppConfig examples using AWS CLI: delete-environment."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples-5.md
---

# AWS AppConfig examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_appconfig_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS AppConfig examples using AWS CLI: delete-environment.

## delete-environment

<a name="appconfig_DeleteEnvironment_cli_topic"></a>

The following code example shows how to use delete-environment.

AWS CLI
To delete an environment
The following delete-environment example deletes the specified application environment.

```
aws appconfig delete-environment \
    --application-id {{339ohji}} \
    --environment-id {{54j1r29}}
```
This command produces no output.
For more information, see [Step 2: Creating an environment](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-creating-environment.html) in the *AWS AppConfig User Guide*.
+  For API details, see [DeleteEnvironment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/delete-environment.html) in *AWS CLI Command Reference*.

## delete-extension-association

<a name="appconfig_DeleteExtensionAssociation_cli_topic"></a>

The following code example shows how to use delete-extension-association.

AWS CLI
To delete an extension association
The following delete-extension-association example deletes an extension association from AWS AppConfig.

```
aws appconfig delete-extension-association \
    --extension-association-id {{a1b2c3d4}}
```
This command produces no output.
For more information, see [Working with AWS AppConfig extensions](https://docs.aws.amazon.com/appconfig/latest/userguide/working-with-appconfig-extensions.html) in the *AWS AppConfig User Guide*.
+  For API details, see [DeleteExtensionAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/delete-extension-association.html) in *AWS CLI Command Reference*.

## delete-extension

<a name="appconfig_DeleteExtension_cli_topic"></a>

The following code example shows how to use delete-extension.

AWS CLI
To delete an extension
The following delete-extension example deletes an extension from AWS AppConfig.

```
aws appconfig delete-extension \
    --extension-identifier {{S3-backup-extension}}
```
This command produces no output.
For more information, see [Working with AWS AppConfig extensions](https://docs.aws.amazon.com/appconfig/latest/userguide/working-with-appconfig-extensions.html) in the *AWS AppConfig User Guide*.
+  For API details, see [DeleteExtension](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/delete-extension.html) in *AWS CLI Command Reference*.

## delete-hosted-configuration-version

<a name="appconfig_DeleteHostedConfigurationVersion_cli_topic"></a>

The following code example shows how to use delete-hosted-configuration-version.

AWS CLI
To delete a hosted configuration version
The following delete-hosted-configuration-version example deletes a configuration version hosted in the AWS AppConfig hosted configuration store.

```
aws appconfig delete-hosted-configuration-version \
    --application-id {{339ohji}} \
    --configuration-profile-id {{ur8hx2f}} \
    --version-number {{1}}
```
This command produces no output.
For more information, see [Step 3: Creating a configuration and a configuration profile](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-creating-configuration-and-profile.html) in the *AWS AppConfig User Guide*.
+  For API details, see [DeleteHostedConfigurationVersion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/delete-hosted-configuration-version.html) in *AWS CLI Command Reference*.
