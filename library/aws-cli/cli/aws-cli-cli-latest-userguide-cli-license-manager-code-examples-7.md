---
title: "License Manager examples using AWS CLI: update-license-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_license-manager_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use License Manager examples using AWS CLI: update-license-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-license-manager-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-license-manager-code-examples-6.md
---

# License Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_license-manager_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use License Manager examples using AWS CLI: update-license-configuration.

## update-license-configuration

<a name="license-manager_UpdateLicenseConfiguration_cli_topic"></a>

The following code example shows how to use update-license-configuration.

AWS CLI
To update a license configuration
The following update-license-configuration example updates the specified license configuration to remove the hard limit.

```
aws license-manager update-license-configuration \
    --no-license-count-hard-limit \
    --license-configuration-arn {{arn:aws:license-manager:us-west-2:123456789012:license-configuration:lic-6eb6586f508a786a2ba4f56c1EXAMPLE}}
```
This command produces no output.
For more information, see [Edit a self-managed license in License Manager](https://docs.aws.amazon.com/license-manager/latest/userguide/modify-license-configuration.html) in the *AWS License Manager User Guide*.
The following update-license-configuration example updates the specified license configuration to change its status to DISABLED.

```
aws license-manager update-license-configuration \
    --license-configuration-status {{DISABLED}} \
    --license-configuration-arn {{arn:aws:license-manager:us-west-2:123456789012:license-configuration:lic-6eb6586f508a786a2ba4f56c1EXAMPLE}}
```
This command produces no output.
For more information, see [Deactivate a self-managed license in License Manager](https://docs.aws.amazon.com/license-manager/latest/userguide/deactivate-license-configuration.html) in the *AWS License Manager User Guide*.
+  For API details, see [UpdateLicenseConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/license-manager/update-license-configuration.html) in *AWS CLI Command Reference*.

## update-license-specifications-for-resource

<a name="license-manager_UpdateLicenseSpecificationsForResource_cli_topic"></a>

The following code example shows how to use update-license-specifications-for-resource.

AWS CLI
To update the license configurations for a resource
The following update-license-specifications-for-resource example replaces the license configuration associated with the specified Amazon Machine Image (AMI) by removing one license configuration and adding another.

```
aws license-manager update-license-specifications-for-resource \
    --resource-arn {{arn:aws:ec2:us-west-2::image/ami-1234567890abcdef0}} \
    --remove-license-specifications {{LicenseConfigurationArn=arn:aws:license-manager:us-west-2:123456789012:license-configuration:lic-38b658717b87478aaa7c00883EXAMPLE}} \
    --add-license-specifications {{LicenseConfigurationArn=arn:aws:license-manager:us-west-2:123456789012:license-configuration:lic-42b6deb06e5399a980d555927EXAMPLE}}
```
This command produces no output.
For more information, see [Self-managed licenses in License Manager](https://docs.aws.amazon.com/license-manager/latest/userguide/license-configurations.html) in the *AWS License Manager User Guide*.
+  For API details, see [UpdateLicenseSpecificationsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/license-manager/update-license-specifications-for-resource.html) in *AWS CLI Command Reference*.

## update-service-settings

<a name="license-manager_UpdateServiceSettings_cli_topic"></a>

The following code example shows how to use update-service-settings.

AWS CLI
To update the License Manager settings
The following update-service-settings example enables cross-account resource discovery for License Manager in the current AWS Region. The Amazon S3 bucket is the Resource Data Sync required for Systems Manager inventory.

```
aws license-manager update-service-settings \
    --organization-configuration {{EnableIntegration=true}} \
    --enable-cross-accounts-discovery \
    --s3-bucket-arn {{arn:aws:s3:::aws-license-manager-service-abcd1234EXAMPLE}}
```
This command produces no output.
For more information, see [Settings in License Manager](https://docs.aws.amazon.com/license-manager/latest/userguide/settings.html) in the *AWS License Manager User Guide*.
+  For API details, see [UpdateServiceSettings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/license-manager/update-service-settings.html) in *AWS CLI Command Reference*.
