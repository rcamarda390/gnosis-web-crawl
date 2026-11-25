---
title: "License Manager examples using AWS CLI: list-associations-for-license-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_license-manager_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use License Manager examples using AWS CLI: list-associations-for-license-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-license-manager-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-license-manager-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-license-manager-code-examples-4.md
---

# License Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_license-manager_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use License Manager examples using AWS CLI: list-associations-for-license-configuration.

## list-associations-for-license-configuration

<a name="license-manager_ListAssociationsForLicenseConfiguration_cli_topic"></a>

The following code example shows how to use list-associations-for-license-configuration.

AWS CLI
To get associations for a license configuration
The following list-associations-for-license-configuration example displays detailed information for the associations of the specified license configuration.

```
aws license-manager list-associations-for-license-configuration \
    --license-configuration-arn {{arn:aws:license-manager:us-west-2:123456789012:license-configuration:lic-38b658717b87478aaa7c00883EXAMPLE}}
```
Output:

```
{
    "LicenseConfigurationAssociations": [
        {
            "ResourceArn": "arn:aws:ec2:us-west-2::image/ami-1234567890abcdef0",
            "ResourceType": "EC2_AMI",
            "ResourceOwnerId": "123456789012",
            "AssociationTime": 1568825118.617
        },
        {
            "ResourceArn": "arn:aws:ec2:us-west-2::image/ami-0abcdef1234567890",
            "ResourceType": "EC2_AMI",
            "ResourceOwnerId": "123456789012",
            "AssociationTime": 1568825118.946
        }
    ]
}
```
For more information, see [View self-managed licenses in License Manager](https://docs.aws.amazon.com/license-manager/latest/userguide/view-license-configuration.html) in the *AWS License Manager User Guide*.
+  For API details, see [ListAssociationsForLicenseConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/license-manager/list-associations-for-license-configuration.html) in *AWS CLI Command Reference*.

## list-license-configurations

<a name="license-manager_ListLicenseConfigurations_cli_topic"></a>

The following code example shows how to use list-license-configurations.

AWS CLI
Example 1: To list all of your license configurations
The following list-license-configurations example lists all your license configurations.

```
aws license-manager list-license-configurations
```
Output:

## list-license-configurations (cont. 1)

```
{
    "LicenseConfigurations": [
        {
            "LicenseConfigurationId": "lic-6eb6586f508a786a2ba4f56c1EXAMPLE",
            "LicenseConfigurationArn": "arn:aws:license-manager:us-west-2:123456789012:license-configuration:lic-6eb6586f508a786a2ba4f56c1EXAMPLE",
            "Name": "my-license-configuration",
            "LicenseCountingType": "Core",
            "LicenseRules": [],
            "LicenseCount": 10,
            "LicenseCountHardLimit": true,
            "ConsumedLicenses": 0,
            "Status": "AVAILABLE",
            "OwnerAccountId": "123456789012",
            "ConsumedLicenseSummaryList": [
                {
                    "ResourceType": "EC2_INSTANCE",
                    "ConsumedLicenses": 0
                },
                {
                    "ResourceType": "EC2_HOST",
                    "ConsumedLicenses": 0
                },
                {
                    "ResourceType": "SYSTEMS_MANAGER_MANAGED_INSTANCE",
                    "ConsumedLicenses": 0
                }
            ],
            "ManagedResourceSummaryList": [
                {
                    "ResourceType": "EC2_INSTANCE",
                    "AssociationCount": 0
                },
                {
                    "ResourceType": "EC2_HOST",
                    "AssociationCount": 0
                },
                {
                    "ResourceType": "EC2_AMI",
                    "AssociationCount": 0
                },
                {
                    "ResourceType": "SYSTEMS_MANAGER_MANAGED_INSTANCE",
                    "AssociationCount": 0
                }
            ]
        }
    ]
}
```
For more information, see [View self-managed licenses in License Manager](https://docs.aws.amazon.com/license-manager/latest/userguide/view-license-configuration.html) in the *AWS License Manager User Guide*.
Example 2: To list a specific license configuration
