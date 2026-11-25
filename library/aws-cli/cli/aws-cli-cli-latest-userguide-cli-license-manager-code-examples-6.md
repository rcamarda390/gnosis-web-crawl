---
title: "License Manager examples using AWS CLI: list-usage-for-license-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_license-manager_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use License Manager examples using AWS CLI: list-usage-for-license-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-license-manager-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-license-manager-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-license-manager-code-examples-7.md
---

# License Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_license-manager_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use License Manager examples using AWS CLI: list-usage-for-license-configuration.

## list-usage-for-license-configuration

<a name="license-manager_ListUsageForLicenseConfiguration_cli_topic"></a>

The following code example shows how to use list-usage-for-license-configuration.

AWS CLI
To list the licenses in use for a license configuration
The following list-usage-for-license-configuration example lists information about the resources using licenses for the specified license configuration. For example, if the license type is vCPU, any instances consume one license per vCPU.

```
aws license-manager list-usage-for-license-configuration \
    --license-configuration-arn {{arn:aws:license-manager:us-west-2:123456789012:license-configuration:lic-38b658717b87478aaa7c00883EXAMPLE}}
```
Output:

```
{
    "LicenseConfigurationUsageList": [
        {
            "ResourceArn": "arn:aws:ec2:us-west-2:123456789012:instance/i-04a636d18e83cfacb",
            "ResourceType": "EC2_INSTANCE",
            "ResourceStatus": "running",
            "ResourceOwnerId": "123456789012",
            "AssociationTime": 1570892850.519,
            "ConsumedLicenses": 2
        }
    ]
}
```
For more information, see [View self-managed licenses in License Manager](https://docs.aws.amazon.com/license-manager/latest/userguide/view-license-configuration.html) in the *AWS License Manager User Guide*.
+  For API details, see [ListUsageForLicenseConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/license-manager/list-usage-for-license-configuration.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="license-manager_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To add a tag a license configuration
The following tag-resource example adds the specified tag (key name and value) to the specified license configuration.

```
aws license-manager tag-resource \
    --tags {{Key=project,Value=lima}} \
    --resource-arn {{arn:aws:license-manager:us-west-2:123456789012:license-configuration:lic-6eb6586f508a786a2ba4f56c1EXAMPLE}}
```
This command produces no output.
For more information, see [Self-managed licenses in License Manager](https://docs.aws.amazon.com/license-manager/latest/userguide/license-configurations.html) in the *AWS License Manager User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/license-manager/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="license-manager_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove tags from a license configuration
The following untag-resource example removes the specified tag (key name and resource) from the specified license configuration.

```
aws license-manager untag-resource \
    --tag-keys {{project}} \
    --resource-arn {{arn:aws:license-manager:us-west-2:123456789012:license-configuration:lic-6eb6586f508a786a2ba4f56c1EXAMPLE}}
```
This command produces no output.
For more information, see [Self-managed licenses in License Manager](https://docs.aws.amazon.com/license-manager/latest/userguide/license-configurations.html) in the *AWS License Manager User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/license-manager/untag-resource.html) in *AWS CLI Command Reference*.
