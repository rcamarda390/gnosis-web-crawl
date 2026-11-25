---
title: "License Manager examples using AWS CLI: list-license-configurations (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_license-manager_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use License Manager examples using AWS CLI: list-license-configurations (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-license-manager-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-license-manager-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-license-manager-code-examples-5.md
---

# License Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_license-manager_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use License Manager examples using AWS CLI: list-license-configurations (cont. 2).

## list-license-configurations (cont. 2)

The following list-license-configurations example lists only the specified license configuration.

```
aws license-manager list-license-configurations \
    --license-configuration-arns {{arn:aws:license-manager:us-west-2:123456789012:license-configuration:lic-38b658717b87478aaa7c00883EXAMPLE}}
```
Output:

```
{
    "LicenseConfigurations": [
        {
            "LicenseConfigurationId": "lic-38b658717b87478aaa7c00883EXAMPLE",
            "LicenseConfigurationArn": "arn:aws:license-manager:us-west-2:123456789012:license-configuration:lic-38b658717b87478aaa7c00883EXAMPLE",
            "Name": "my-license-configuration",
            "LicenseCountingType": "vCPU",
            "LicenseRules": [],
            "LicenseCount": 10,
            "LicenseCountHardLimit": false,
            "ConsumedLicenses": 0,
            "Status": "AVAILABLE",
            "OwnerAccountId": "123456789012",
            "ConsumedLicenseSummaryList": [
                {
                    "ResourceType": "EC2_INSTANCE",
                    "ConsumedLicenses": 0
                }
            ],
            "ManagedResourceSummaryList": [
                {
                    "ResourceType": "EC2_INSTANCE",
                    "AssociationCount": 0
                }
            ]
        }
    ]
}
```
For more information, see [View self-managed licenses in License Manager](https://docs.aws.amazon.com/license-manager/latest/userguide/view-license-configuration.html) in the *AWS License Manager User Guide*.
+  For API details, see [ListLicenseConfigurations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/license-manager/list-license-configurations.html) in *AWS CLI Command Reference*.

## list-license-specifications-for-resource

<a name="license-manager_ListLicenseSpecificationsForResource_cli_topic"></a>

The following code example shows how to use list-license-specifications-for-resource.

AWS CLI
To list the license configurations for a resource
The following list-license-specifications-for-resource example lists the license configurations associated with the specified Amazon Machine Image (AMI).

```
aws license-manager list-license-specifications-for-resource \
    --resource-arn {{arn:aws:ec2:us-west-2::image/ami-1234567890abcdef0}}
```
Output:

```
{
    "LicenseSpecifications": [
        {
            "LicenseConfigurationArn": "arn:aws:license-manager:us-west-2:123456789012:license-configuration:lic-38b658717b87478aaa7c00883EXAMPLE"
        }
    ]
}
```
For more information, see [Self-managed licenses in License Manager](https://docs.aws.amazon.com/license-manager/latest/userguide/license-configurations.html) in the *AWS License Manager User Guide*.
+  For API details, see [ListLicenseSpecificationsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/license-manager/list-license-specifications-for-resource.html) in *AWS CLI Command Reference*.
